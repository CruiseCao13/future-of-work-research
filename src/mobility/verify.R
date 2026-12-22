# Independent calculations from the published factual extracts and the fixed employer wave.
raw <- function(key) read.csv(paste0("data/snapshots/mobility_", key, ".csv"))
tab <- function(key) read.csv(paste0("tables/mobility_", key, ".csv"))
check <- function(x, y) {
  stopifnot(identical(is.na(x), is.na(y)), all(abs(x - y) <= 0.00000051, na.rm = TRUE))
}

op <- raw("operator")
out <- tab("operators")
check(out$low_pp, 100 * op$coefficient - 196 * op$cluster_se)
check(out$high_pp, 100 * op$coefficient + 196 * op$cluster_se)
cohort <- raw("survival")
remaining <- tab("exits")
for (i in seq_len(nrow(remaining))) {
  line <- remaining[i, ]
  rate <- cohort[[line$sector]]
  first <- rate[line$from_age + 1]
  last <- rate[line$to_age + 1]
  check(line$conditional_exit_pct, 100 * (first - last) / first)
  check(line$first_age_below_half, min(which(rate < 50)) - 1)
}
h <- tab("hurdles")
fees <- raw("fees")
k <- function(x) paste(x$programme, x$group, x$study)
prices <- rowSums(fees[, c("acceptance_sgd", paste0("semester", 1:4, "_sgd"))])
check(prices, fees$fee_sgd)
check(h$tuition, prices[match(k(h), k(fees))] |> unname())
delay <- h$months_studying + h$months_searching
n <- pmax(0, h$horizon_years * 12 - delay)
g <- (1 - h$annual_premium_decay)^(1/12)
equivalent <- ifelse(g == 1, n, (1 - g^n) / (1 - g))
cost <- h$tuition + delay * h$assumed_monthly_cash_lost
check(h$first_month_net_gain_required_sgd, ifelse(n == 0, NA, cost / equivalent))
check(h$total_at_risk_sgd, cost)
check(h$earning_months, n)

deduct <- raw("tax")
residual <- deduct$gross_ppp_usd * (100 - deduct$avg_personal_rate_pct) / 100
check(tab("tax")$after_tax_proxy_ppp_usd, residual)
gaps <- tab("contrasts")
d <- residual[match(gaps$higher_gross, deduct$iso)] - residual[match(gaps$lower_gross, deduct$iso)]
check(gaps$annual_after_tax_proxy_gap, d)
check(gaps$monthly_abs_gap_ppp_usd, abs(d) / 12)
stopifnot(sum(d < 0) == 5, nrow(gaps) == choose(nrow(deduct), 2))

ads <- read.csv("data/processed/hiring_ads.csv", na.strings = "")
for (s in c("Python", "SQL", "R", "Presentation", "AI")) {
  use <- ads$sg_only == 1 & (if (s == "AI") ads$ai_outside_notice == 1 else
    vapply(strsplit(ads$skills, "|", fixed=TRUE), function(v) s %in% v, logical(1)))
  counts <- tapply(ads$employer[use], ads$segment[use], function(e) length(unique(e)))
  expected <- subset(tab("reach"), sample == "strict" & skill == s)
  stopifnot(expected$segment_count == sum(counts >= 2), expected$segment_count_3 == sum(counts >= 3))
}
cat("Mobility verified:", nrow(h), "fee scenarios,", nrow(remaining), "exit contrasts,",
    nrow(out), "published coefficients,", nrow(gaps), "tax contrasts and five strict skill checks.\n")
