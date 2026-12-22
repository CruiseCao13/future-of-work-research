# Independent base-R checks from the public feature snapshot.
load_csv <- function(path) {
  read.csv(path, colClasses = "character", na.strings = NULL,
           check.names = FALSE, fileEncoding = "UTF-8")
}
ads <- load_csv("data/processed/hiring_ads.csv")
excluded <- load_csv("data/metadata/hiring_excluded.csv")
published <- load_csv("tables/hiring_samples.csv")
missing <- load_csv("tables/hiring_missing.csv")
collection <- load_csv("data/metadata/hiring_collection.csv")
labels <- load_csv("data/metadata/hiring_labels.csv")
stopifnot(nrow(ads) == length(unique(ads$ad_id)),
          nrow(ads) == length(unique(ads$url)),
          all(excluded$representative %in% ads$ad_id),
          nrow(ads) + nrow(excluded) == sum(as.numeric(collection$candidate)),
          identical(names(ads), missing$field))
blanks <- vapply(ads, function(column) sum(!nzchar(column)), integer(1))
stopifnot(all(blanks == as.integer(missing$blank)),
          all((nrow(ads) - blanks) == as.integer(missing$recorded)))

technical <- ads[ads$technical == "1", ]
leader <- names(which.max(table(technical$employer)))
groups <- list(
  "All" = ads,
  "Strict Singapore" = ads[ads$sg_only == "1", ],
  "Technical" = technical,
  "Technical strict Singapore" = technical[technical$sg_only == "1", ],
  "Technical excluding largest" = technical[technical$employer != leader, ],
  "Before collapsing" = rbind(ads, excluded),
  "Published 2026" = ads[startsWith(ads$first_published, "2026"), ]
)
for (level in c("early", "senior", "unclear")) {
  groups[[paste0(toupper(substr(level, 1, 1)), substring(level, 2))]] <-
    ads[ads$level == level, ]
  groups[[paste("Technical", level)]] <- technical[technical$level == level, ]
}
stopifnot(setequal(names(groups), published$sample))
for (label in names(groups)) {
  frame <- groups[[label]]
  summary_row <- published[published$sample == label, ]
  counts <- table(frame$employer)
  shares <- prop.table(counts)
  mention <- function(term) {
    vapply(strsplit(frame$skills, "|", fixed = TRUE),
           function(items) term %in% items, logical(1))
  }
  checks <- c(
    ads = nrow(frame), employers = length(counts), largest_ads = max(counts),
    sg_only = sum(frame$sg_only == "1"),
    candidate_or_minimum = sum(grepl("candidate|minimum", frame$sections)),
    degree_mentions = sum(nzchar(frame$degree_mentions)),
    experience_mentions = sum(nzchar(frame$experience_floor_mention)),
    salary = sum(nzchar(frame$salary_min)),
    annual_base = sum(frame$pay_basis == "base" & frame$frequency == "annual"),
    filtered_ai = sum(frame$ai_outside_notice == "1"),
    python_and_sql = sum(mention("Python") & mention("SQL"))
  )
  for (term in c("Python", "SQL", "R", "C++", "Java", "Go", "AI", "ML", "AWS", "Docker")) {
    checks[term] <- sum(mention(term))
  }
  stopifnot(all(checks == as.numeric(unlist(summary_row[names(checks)]))),
            summary_row$largest %in% names(counts)[counts == max(counts)],
            abs(100 * max(shares) - as.numeric(summary_row$top_share_pct)) <= 0.005000001,
            abs(sum(shares^2) - as.numeric(summary_row$hhi)) <= 0.000005001)
}
stopifnot(sum(labels$reviewed != labels$initial_rule) == 2L,
          sum(labels$reviewed != labels$revised_rule) == 0L)
cat(sprintf("Hiring verification passed for %d ads, %d fields and %d analysis groups.\n",
            nrow(ads), ncol(ads), length(groups)))
