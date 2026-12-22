# Independent checks of linkage counts, employer weights and entry definitions.
read_data <- function(file) read.csv(file, stringsAsFactors=FALSE, na.strings="", check.names=FALSE)
a <- read_data("data/processed/expansion_ads.csv")
s <- read_data("tables/expansion_sensitivity.csv")
f <- read_data("data/metadata/expansion_screen.csv")
x <- read_data("data/metadata/expansion_excluded.csv")
g <- read_data("data/metadata/expansion_context.csv")
i <- read_data("tables/expansion_invitations.csv")
stopifnot(nrow(a)+nrow(x)==f$eligible, !anyDuplicated(a$ad_id),
          f$singapore==f$eligible+f$same_id+f$internal+f$pool+f$referral+f$geography,
          all(x$representative %in% a$ad_id))
e <- a$experience_tag %in% "Entry level"
indicator <- a$entry_cue==1 | e
top <- names(sort(table(a$employer),decreasing=TRUE))[1:4]
strict <- a$sg_only==1 & a$internship==0 & substr(a$feed_date,1,4)=="2026"
recent <- a$feed_date>="2026-09-01" & a$feed_date<="2026-10-31"
cut <- a$contract==0 & a$remote==0
is2026 <- substr(a$feed_date,1,4)=="2026"
groups <- list(rep(TRUE,nrow(a)),is2026,recent,strict,strict & !a$employer %in% top,
               strict & cut,is2026 & a$other_country==1,a$sponsor_token==1)
for(k in seq_along(groups)) {
    w <- groups[[k]]
    z <- s[k,]
    stopifnot(sum(w)==z$n, sum(indicator[w])==z$either,
              sum(!is.na(a$salary_min[w]) | !is.na(a$salary_max[w]))==z$sgd,
              sum(!is.na(a$experience_floor_mention[w]))==z$candidate_floor,
              abs(sum(prop.table(table(a$employer[w]))^2)-z$hhi)<0.000001,
              abs(100*mean(tapply(indicator[w],a$employer[w],mean))-z$equal_poster_pct)<0.000001)
}
invite <- a$ad_id %in% g$ad_id[g$meaning=="invitation"]
subsets <- list(strict,strict & !a$employer %in% top,strict & recent, strict & cut)
for(k in seq_along(subsets)){
    w <- subsets[[k]] & invite
    absent <- w & !e & a$level!="early"
    stopifnot(sum(w)==i$invited[k],sum(absent)==i$outside_tag_and_early_title[k],
              length(unique(a$employer[absent]))==i$posters_outside_both[k])
}
p <- read_data("data/snapshots/expansion_public.csv")
y <- read_data("tables/expansion_public.csv")
stopifnot(max(abs(100*p$ordinary_tag/p$ordinary-y$ordinary_tag_pct))<0.000001,
          max(abs(100*p$ordinary_zero/p$ordinary-y$ordinary_zero_pct))<0.000001)
cat("Checked",nrow(a),"Workable representatives,",length(groups),"sample contrasts,",nrow(y),"archive aggregates and",sum(invite),"coded invitations.\n")
