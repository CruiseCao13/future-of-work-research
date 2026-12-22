# Reconstruct observed gates from inputs rather than Python status columns.
raw <- read.csv("data/processed/access_ads.csv", stringsAsFactors = FALSE)
tab <- read.csv("tables/access_paths.csv", stringsAsFactors = FALSE)
audit <- read.csv("tables/access_cases.csv", stringsAsFactors = FALSE)
stopifnot(!anyDuplicated(raw$ad_id), nrow(raw) == 105, length(unique(raw$employer)) == 31)
years <- !is.na(raw$years) & raw$years >= 2
other <- raw$ad_id %in% c("HG-carta-8234954003", "HG-datadog-8442250","PSA-493825","PSA-493791")
gate <- ifelse(years | other, 4, 2)
gate[grepl("Graduation December", raw$exception)] <- 5
pass <- ifelse(nzchar(raw$citizenship), 5, gate)
stopifnot(identical(raw$ad_id, audit$ad_id), all(gate == audit$class_unknown_rights),
          all(pass == audit$class_needs_new_pass), sum(raw$invitation)==9,
          sum(nzchar(raw$previous_cluster))==46)
for (i in seq_len(nrow(tab))) {
    keep <- raw$path == tab$path[i]
    stopifnot(sum(keep)==tab$ads[i],sum(years[keep])==tab$two_plus[i],
              sum(keep & gate==2)==tab$unknown[i],sum(keep & pass==5)==tab$pass_conflict[i])
}
old <- read.csv("data/processed/hiring_ads.csv")
paid <- old$currency=="SGD" & (!is.na(old$salary_min) | !is.na(old$salary_max))
stopifnot(sum(paid)==22,length(unique(old$employer[paid]))==11)
cat("Entry gates verified for 105 published cases. Nine explicit invitations.\n")
