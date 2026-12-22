# Reconstruct cross-industry differences, conditional shares and bounds.
load_atlas <- function(key, folder = "data/snapshots") {
  read.csv(file.path(folder, paste0("atlas_", key, ".csv")), na.strings = "")
}
moves <- load_atlas("movers")
bounds <- load_atlas("bounds", "tables")
m <- merge(moves, bounds, by = c("year", "age"))
stopifnot(nrow(m) == 10L,
          all(abs(m$lower_pct - pmax(0, m$ending_pmet_pct - (100 - m$gain_pct))) < 1e-8),
          all(m$upper_pct == pmin(m$ending_pmet_pct, m$gain_pct)))
s <- subset(load_atlas("industries"), changed_industry == 1 & origin != "Other")
stopifnot(abs(sum(s$share_switchers_pct) - 97.7) < 1e-8)
f <- function(o) {
  x <- s[s$origin==o, c("destination", "gain_pct", "loss_pct", "median_real_change_pct")]
  as.numeric(x[x$destination=="Higher", -1] - x[x$destination=="Lower", -1])
}
a <- subset(load_atlas("status"), age == "All")
b <- subset(load_atlas("links"),source_id == "AT-RESET")
actual <- c(prod(b$share_pct)/100, f("Lower"), f("Higher"),
            100 * (a$from_employee_thousands[a$year==2025] / a$from_employee_thousands[a$year==2021] - 1))
reported <- load_atlas("contrasts","tables")
net <- load_atlas("network","tables")
stopifnot(length(actual)==nrow(reported), max(abs(actual - reported$value)) < 1e-8,
          all(is.na(net$share_pct[net$evidence=="account"])),
          abs(net$share_pct[net$source_id=="AT-MED" & net$evidence=="group"] - 800/18)<0.000051,
          sum(net$source_id=="AT-US")==26,
          sum(net$source_id=="AT-STATUS")==10)
cat("Atlas checks passed for",nrow(net),"edges,",nrow(m),"intersection ranges and",length(actual),"contrasts.\n")
profile <- load_atlas("pmet_profile")
pmet <- load_atlas("coverage", "tables")
r <- subset(m, year == 2025 & age == "25-64")
weights <- as.numeric(r[1, paste0(profile$income_group, "_pct")])
gap <- sum(weights*profile$pmet_within_group_pct)/100-r$ending_pmet_pct
stopifnot(abs(gap-pmet$gap_pp[pmet$rounding_case==0]) < 1e-8, min(pmet$gap_pp)>1.4)
