# Independent calculations from source CSVs using only base R.
raw <- "data/snapshots/sg-2026-12-22"
read <- function(x) read.csv(file.path(raw, paste0(x, ".csv")), check.names=FALSE,
                            na.strings=c("na","N.A.","-"), stringsAsFactors=FALSE)
result <- function(x) read.csv(paste0("tables/sg_",x,".csv"),check.names=FALSE)
eq <- function(a,b) {
  stopifnot(length(a)==length(b), identical(is.na(unname(a)), is.na(unname(b))),
            all(abs(as.numeric(a)-as.numeric(b))<=1e-6,na.rm=TRUE))
}
a <- read("change")
q <- read("quarterly")
sectors <- result("sectors")
norm <- function(x) gsub(" And "," & ",trimws(x), fixed=TRUE)
for (i in 1:nrow(sectors)) {
  s <- sectors[i,]
  y <- as.numeric(a[norm(a$DataSeries)==s$sector,as.character(2017:2025)])
  windows <- matrix(y,nrow=3)
  eq(colSums(windows),unlist(s[2:4]))
  stopifnot(as.logical(s$persistent)==(all(colSums(windows)>0) && all(y[7:9]>0)))
  eq(q[norm(q$DataSeries)==s$sector,"20263Q"],s$q3_2026)
}
g <- read("graduates")
g$school[is.na(g$school)] <- ""
keys <- c("university","school","degree")
for (key in keys) g[[key]] <- trimws(g[[key]])
g <- subset(g,!grepl("Cum Laude|#|\\^|\\*\\*|\\bLaws?\\b|Pharmacy|Medicine|Architecture",degree,ignore.case=TRUE))
cpi <- read("cpi")
cpi <- cpi[trimws(cpi$DataSeries)=="All Items",]
for (start in c(2019,2021,2022,2023)) {
  x <- merge(subset(g,year==start),subset(g,year==2024),by=keys)
  x <- subset(x,complete.cases(gross_monthly_median.x,gross_monthly_median.y,employment_rate_ft_perm.x,employment_rate_ft_perm.y))
  expected <- subset(result("sensitivity"),sample=="regular" & end==2024)
  expected <- expected[expected$start==start,]
  eq(nrow(x),expected$cells)
  eq(median(x$employment_rate_ft_perm.y-x$employment_rate_ft_perm.x),expected$median_change_pp)
  ratio <- x$gross_monthly_median.y/x$gross_monthly_median.x
  eq(median(ratio*cpi[[as.character(start)]]/cpi[["2024"]]-1)*100,expected$median_real_pct)
}
w <- read("wages")$mthly_gross_wage_50_pctile
eq(c(length(w),mean(w),sd(w),quantile(w,c(.25,.5,.75))),unlist(result("wage_summary")[1,-1]))
cols <- sort(grep("^20(1[6-9]|2[0-6])[1-4]Q$",names(q),value=TRUE))
obs <- as.numeric(q[q$DataSeries=="Total",cols])
for (method in c("previous","seasonal","average")) {
  err <- sapply(which(cols>="20191Q"),function(i) switch(method,
      previous=obs[i-1],seasonal=obs[i-4],average=mean(obs[(i-4):(i-1)]))-obs[i])
  ref <- result("errors")
  eq(c(mean(abs(err)),mean(err),sqrt(mean(err^2))),unlist(ref[ref$method==method & ref$window=="all",4:6]))
}
cat("R verified sector changes, matched cohorts, CPI, wage summaries and rolling errors.\n")
