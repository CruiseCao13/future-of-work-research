# Independent recalculation from the frozen primary-source extracts, using base R only.
load_csv <- function(name, folder = "data/snapshots") {
  read.csv(file.path(folder, paste0("comparison_", name, ".csv")),
           stringsAsFactors = FALSE, na.strings = "", fileEncoding = "UTF-8")
}
b <- subset(load_csv("bls"), nem != "00-0000")
d <- load_csv("onet")
m <- load_csv("markets", "tables")
w <- load_csv("wdi")
ranks <- load_csv("sensitivity", "tables")
stopifnot(nrow(b) == 831, sum(is.na(b$wage_median_usd)) == 6)
stopifnot(abs(sum(b$openings_annual_k[b$growth_pct < 0]) - 4344.6) < 1e-8)
idx <- match(paste0(b$nem, ".00"), d$onet)
rho <- cor(b$growth_pct, d$automation_context[idx], method = "spearman", use = "complete.obs")
stopifnot(abs(rho - (-0.15537657339785063)) < 1e-10)
# Recreate inclusion conditions, ordinal transformations and preference rankings.
eligible <- grepl("^(13|15|17|49)-", b$nem) & !is.na(idx) &
  !grepl("all other$", b$occupation, ignore.case = TRUE) & b$jobs_2025_k >= 10 &
  complete.cases(b[, c("wage_median_usd", "openings_annual_k", "growth_pct", "education", "experience")])
z <- b[eligible, ]
published <- ranks[match(z$nem, ranks$nem), ]
pct <- function(x) (rank(x, ties.method = "average") - 1) / (length(x) - 1)
inputs <- cbind(pct(z$wage_median_usd), pct(z$openings_annual_k), pct(z$growth_pct),
                !grepl("Bachelor|Master|Doctoral", z$education), z$experience == "None")
weights <- rbind(c(20, 20, 20, 20, 20), c(60, 10, 10, 10, 10), c(10, 10, 10, 35, 35),
                 c(10, 20, 50, 10, 10), c(50, 0, 0, 25, 25))
labels <- c("balanced", "pay", "entry", "expansion", "observed")
scores <- round(inputs %*% t(weights), 9)
ordinal <- function(x) rank(-x, ties.method = "min")
deltas <- abs(scores - as.matrix(published[, labels]))
stopifnot(nrow(z) == 115, max(deltas) < 1e-6)
for (j in seq_along(labels)) {
  stopifnot(all(ordinal(scores[,j]) == published[[paste0(labels[j], "_rank")]]))
}
flat <- rowMeans(cbind(inputs[, c(1, 4, 5)], pct(pmax(z$openings_annual_k - z$change_k / 10, 0))))
stopifnot(all(ordinal(round(flat, 9)) == published$flat_rank))
dominated <- apply(inputs, 1, function(candidate) {
  diff <- sweep(inputs, 2, candidate, "-")
  any(apply(diff, 1, min) >= 0 & apply(diff, 1, max) > 0)
})
stopifnot(all(!dominated == as.logical(published$frontier)))
a <- subset(w, year == 2016)
e <- subset(w, year == 2025)
a <- a[match(e$iso, a$iso), ]
m <- m[match(e$iso, m$iso), ]
price <- 100 * e$consumption_ppp / e$fx_lcu_per_usd
cagr <- 100 * expm1((log(e$labour_force) - log(a$labour_force)) / 9)
stopifnot(all(is.na(price) == is.na(m$relative_price_pct)),
          max(abs(price - m$relative_price_pct), na.rm = TRUE) < 1e-5,
          max(abs(cagr - m$labour_force_cagr_pct)) < 1e-7)
cat(sprintf("US categories %d, scored %d, maximum score difference %.3g, Spearman rho %.6f\n",
            nrow(b), nrow(z), max(deltas), rho))
cat(sprintf("WDI price index maximum difference %.3g, labour force CAGR maximum difference %.3g\n",
            max(abs(price - m$relative_price_pct), na.rm = TRUE), max(abs(cagr - m$labour_force_cagr_pct))))
earnings <- merge(load_csv("earnings"), w, by = c("iso", "year"))
diffs <- c(abs(earnings$local / earnings$consumption_ppp - earnings$ilo_ppp),
           abs(earnings$local / earnings$fx_lcu_per_usd - earnings$ilo_usd))
stopifnot(length(diffs) == 6, max(diffs) < 0.0005)
cat(sprintf("Six ILOSTAT conversions matched, maximum absolute difference %.6f\n", max(diffs)))
# Confirm the distributed lookup against wages by MOM title in base R.
sg <- read.csv("data/snapshots/sg-2026-12-22/wages.csv", stringsAsFactors = FALSE)
joined <- load_csv("ssoc", "tables")
stopifnot(nrow(sg) == 523, nrow(joined) == 523, !anyDuplicated(joined$ssoc_2024),
          setequal(sg$occ_desc, joined$occ_desc), sum(joined$link_status == "single") == 482)
dest <- joined$isco_08[match(sg$occ_desc, joined$occ_desc)]
dest[!grepl("^[0-9]{4}$", dest)] <- NA
by_group <- split(sg$mthly_gross_wage_50_pctile, dest)
ratios <- vapply(Filter(function(z) length(z) > 1, by_group), function(z) max(z)/min(z), numeric(1))
published <- load_csv("isco", "tables")
stopifnot(length(ratios) == 108, sum(ratios >= 1.5) == 38,
          max(abs(ratios - published$gross_ratio[match(names(ratios), published$isco_08)])) < 1e-7)
cat(sprintf("Singapore occupation comparison: %d ISCO groups, median gross ratio %.6f\n",
            length(ratios), median(ratios)))
