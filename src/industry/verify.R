# Recalculate selected industry results using only base R and published inputs.
load_industry <- function(key, path = "data/snapshots") {
  read.csv(file.path(path, paste0("industry_", key, ".csv")), stringsAsFactors = FALSE)
}
equal_rounded <- function(x, y) {
  stopifnot(length(x) == length(y), all(abs(x - y) < 1e-5))
}

series <- load_industry("commitments")
check <- load_industry("concordance", "tables")
for (i in seq_len(nrow(check))) {
  x <- check[i, ]
  part <- series[as.character(series$cohort) != x$omitted, ]
  valid <- diff(part$cohort) == 1
  sign_match <- sign(diff(part[[x$indicator]])) * sign(diff(part$expected_jobs))
  stopifnot(sum(sign_match[valid] == 1) == x$same,
            sum(sign_match[valid] == -1) == x$opposite,
            sum(sign_match[valid] == 0) == x$ties)
}
groups <- load_industry("groups")
out <- load_industry("groups", "tables")
for (k in c("expected_jobs", "fai_sgd_m", "expected_va_sgd_m")) {
  equal_rounded(100 * prop.table(groups[[k]]), out[[paste0(k, "_share_pct")]])
}
ads <- load_industry("ai")
x <- load_industry("composition", "tables")
for (i in seq_len(nrow(x))) {
  selected <- !as.logical(x$omit_others[i]) | ads$sector != "Others"
  count <- ads[[paste0("posts_", x$year[i])]]
  focal <- count[ads$sector == "Information and communications"]
  equal_rounded(100 * (1 - focal / sum(count[selected])), x$outside_pct[i])
}
segments <- load_industry("segments")
equal_rounded(100 * segments$operating_income_usd_m / segments$revenue_usd_m,
              load_industry("segments", "tables")$margin_pct)
stock <- load_industry("tech")
equal_rounded(100 * prop.table(stock$workers_2024 - stock$workers_2023),
              load_industry("tech", "tables")$contribution_pct)
cat("Verified industry direction checks, portfolio shares, AI composition, margins and stock changes.\n")
