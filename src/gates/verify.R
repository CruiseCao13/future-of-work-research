# Reassemble the ad panel without using Python grades or flags from the output.
get_csv <- function(path) read.csv(path, stringsAsFactors=FALSE, colClasses="character",
                                  check.names=FALSE, na.strings=character())
old <- get_csv("data/processed/access_ads.csv")
ratings <- get_csv("data/processed/gates_audit.csv")
next_set <- get_csv("data/processed/gates_new.csv")
stopifnot(sum(next_set$include=="0")==1, all(next_set$include %in% c("0","1")))
new <- next_set[next_set$include=="1",]
b <- merge(old, ratings, by="ad_id")
stopifnot(nrow(b)==105, nrow(new)==75)
domain <- c(Infrastructure="A", Supply="B", Equipment="C", Technology="D")
cluster <- c(ifelse(b$path %in% names(domain), domain[b$path], "E"), new$cluster)
focus <- c(b$focus=="1", new$cluster!="A" | new$analytic=="1")
ids <- c(b$ad_id, new$source_id)
targets <- ids
targets[ids=="PL-14740"] <- "PL-14739"
targets[ids=="PL-12039"] <- "PL-14538"
grade <- c(b$grade,new$grade)
dates <- c(b$first_published,new$first_published)
employee <- c(b$employer, new$employer)
employee[employee=="SIA Engineering"] <- "Singapore Airlines"
employee[employee=="NCS"] <- "Singtel Group"
titles <- c(b$title,new$title)
headword <- grepl("\\b(entry|graduate|trainee|junior|apprentice|fresh)\\b",titles,
                  ignore.case=TRUE,perl=TRUE)
body <- c(b$invitation,new$invitation)=="1"
results <- get_csv("tables/gates_samples.csv")
for (sample in c("All","Focused",paste("Focused",LETTERS[1:5]),"Listed in last 90 days","Listed in last 90 days without SIA","No PSA")) {
    sel <- switch(sample,
        All=rep(TRUE,length(ids)), Focused=focus,
        "Listed in last 90 days"=focus & dates>="2026-09-24",
        "Listed in last 90 days without SIA"=focus & dates>="2026-09-24" & employee!="Singapore Airlines",
        "No PSA"=focus & employee!="PSA Singapore",
        focus & cluster==substring(sample,9))
    obs <- results[results$sample==sample,]
    stopifnot(nrow(obs)==1, sum(sel)==as.integer(obs$ads),
              length(unique(targets[sel]))==as.integer(obs$groups),
              length(unique(employee[sel]))==as.integer(obs$employers),
              abs(sum((table(employee[sel])/sum(sel))^2)-as.numeric(obs$hhi))<=5.1e-7,
              sum(headword & sel)==as.integer(obs$title),
              sum(body & sel)==as.integer(obs$invited),
              sum(body & !headword & sel)==as.integer(obs$hidden))
    for (j in c("P","E","U","I","T")) stopifnot(sum(sel & grade==j)==as.integer(obs[[j]]))
}
blind <- get_csv("data/processed/gates_review.csv")
ix <- match(blind$source_id,ids)
stopifnot(!anyNA(ix), sum(grade[ix]==blind$blind_grade)==5,
          all(body[ix]==(blind$blind_invitation=="1")))
cat("Rebuilt 180 role screens including 161 focused advertisements. Checked blind contrasts.\n")
