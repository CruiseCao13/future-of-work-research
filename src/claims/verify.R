# Independent replication of plan counts, search denominators and hypothetical receipts.
input <- function(name) read.csv(sprintf("data/snapshots/%s.csv",name))
result <- function(name) read.csv(sprintf("tables/rights_%s.csv",name))
same <- function(x, y) stopifnot(length(x)==length(y), all(abs(x-y) < 5.1e-7))
plans <- rbind(input("rights_awards"), input("viability_equity"))
with(plans, {
  same(opening + grant + adjustment - vested - forfeit, closing)
  same(grant + adjustment - vested - forfeit, result("awards")$net_unvested_change)
})
search <- input("rights_search")
with(search, {
  stopifnot(raised == searching + deviated + ended_no_purchase + operating +
              exit_positive + exit_negative)
  exited <- acquired - operating
  done <- raised - deviated - searching
  shares <- c(1-acquired/done, 1-exit_positive/exited, 1-exited/acquired,
              1-exit_negative/exited, exit_positive/raised, 1-ended_no_purchase/done)
  same(shares * 100, result("search")$percent)
})
d <- input("rights_member")
same(cumsum(d$dividend_percent / 5) - 3, result("member")$cumulative_after_entry_before_dues_sgd)
balances <- result("boundaries")
pool <- c(0, 0, 100/3, 80/3)
app <- c(97.1, 57.1, -2.9)
same(c(pool, app-19, 12*app-19), balances$conditional_balance)
cat("Reconciled five award years, search and exit populations, cooperative scale and conditional receipts.\n")

# Rebuild follow-up by reading one supplier's dated sequence at a time.
tenders <- read.csv("data/snapshots/opportunity_tenders.csv", colClasses="character")
eligible <- subset(tenders, lines == "1" & status == "Awarded to Suppliers")
stopifnot(all(nzchar(eligible$vendor)))
eligible$day <- as.integer(as.Date(eligible$date))
eligible$fy <- as.integer(eligible$fy)
eligible <- eligible[order(eligible$day),]
series <- split(eligible, eligible$vendor)
check <- result("repeat")
for (year in 2022:2023) {
  histories <- lapply(series, function(x) {
    i <- match(year, x$fy)
    if (is.na(i)) return(NULL)
    elapsed <- x$day - x$day[i]
    previous <- if (any(x$fy < year)) year - max(x$fy[x$fy < year]) else Inf
    mixed <- length(unique(x$buyer[elapsed == 0])) > 1
    eq <- x$buyer == x$buyer[i]
    cbind(previous=previous, mixed=mixed, same=as.integer(eq), elapsed=elapsed)
  })
  histories <- Filter(Negate(is.null), histories)
  for (i in which(check$fy == year)) {
    row <- check[i,]
    codes <- vapply(histories,function(h) {
      if ((h[1,"previous"] <= row$prior_fys) != as.logical(row$seen)) return(-2)
      if (h[1,"mixed"] != 0) return(-1)
      mask <- h[,"elapsed"] > row$excluded_days & h[,"elapsed"] <= row$to_day
      buyers <- h[mask,"same"]
      as.numeric(1 %in% buyers) + 2 * (0 %in% buyers)
    }, numeric(1))
    z <- codes[codes>=0]
    same(c(sum(codes == -1),length(z),sum(z %% 2),sum(z>=2),sum(z==3),sum(z==0),sum(z>0)),
         as.numeric(unlist(row[6:12])))
    same(100*mean(z>0),row$repeat_pct)
  }
}
cat("Verified all 18 follow-up contrasts by supplier history.\n")

broad <- input("rights_followup")
sensitivity <- result("coverage")
same(100*broad$expanded_repeat/broad$labels, sensitivity$expanded_pct)
same(broad$expanded_repeat - sensitivity$any_repeat, sensitivity$additional)
raw_path <- "data/raw/opportunity/2026-12-22/awards.csv"
if (Sys.getenv("RIGHTS_RAW_CHECK") == "1") {
  raw <- read.csv(raw_path,colClasses="character",na.strings=NULL)
  raw <- subset(raw, tender_detail_status != "Awarded to No Suppliers")
  raw$name <- toupper(trimws(raw$supplier_name))
  raw$compact <- gsub("[^[:alnum:]]", "", raw$name)
  raw$day <- as.integer(as.Date(raw$award_date,"%d/%m/%Y"))
  single <- subset(raw, tender_detail_status == "Awarded to Suppliers")
  single <- single[order(single$day),]
  for (year in 2022:2023) {
    first <- as.integer(as.Date(sprintf("%d-04-01",year)))
    annual <- subset(single, day >= first & day < as.integer(as.Date(sprintf("%d-04-01",year+1))))
    prior <- subset(single,day >= first-365 & day < first)$name
    first_day <- subset(annual,day == ave(day,name,FUN=min))
    mixed <- tapply(first_day$agency,first_day$name,function(x) length(unique(x)) > 1)
    index <- subset(first_day,!(name %in% names(mixed)[mixed]))
    index <- index[!duplicated(index$name),]
    for (i in which(broad$fy == year)) {
      present <- index$name %in% prior
      if (broad$lookback[i] == "rolling365") {
        history <- split(single$day,single$name)
        present <- mapply(function(k,d) any(history[[k]] < d & history[[k]] >= d-365),
                          index$name,index$day)
      }
      chosen <- index[as.integer(present) == broad$seen[i],]
      key <- broad$match[i]
      days <- split(raw$day,raw[[key]])
      wins <- mapply(function(k,d) any(days[[k]] > d & days[[k]] <= d + 730),
                     chosen[[key]],chosen$day)
      same(sum(wins),broad$expanded_repeat[i])
      single_days <- split(single$day,single$name)
      core <- mapply(function(k,d) any(single_days[[k]] > d & single_days[[k]] <= d + 730),
                     chosen$name,chosen$day)
      same(sum(core),sensitivity$any_repeat[i])
      same(nrow(chosen),broad$labels[i])
    }
  }
  cat("Recomputed expanded follow-up from original MOF lines.\n")
}
