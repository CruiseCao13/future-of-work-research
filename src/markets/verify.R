# Independently reconstruct the accounts, purchases, sensitivities and sign restrictions.
read_f <- function(name, dir="tables") {
  read.csv(file.path(dir,paste0("markets_",name,".csv")), check.names=FALSE, stringsAsFactors=FALSE)
}
equal <- function(x,y,tol=5.01e-7) {
  stopifnot(length(x)==length(y), all(is.na(x)==is.na(y)), all(abs(x-y)<=tol,na.rm=TRUE))
}
snap <- "data/snapshots"
a <- read_f("accounts",snap)
d <- read_f("distribution")
a0 <- subset(a,year==2019)
a1 <- subset(a,year==2023)
stopifnot(identical(a0$industry,a1$industry),identical(d$industry,a1$industry))
share <- function(z) 100 * sum(z$compensation_m) / sum(z$value_added_m)
equal(a$compensation_m+a$net_tax_m+a$surplus_m,a$value_added_m,0.00021)
equal(100*a1$compensation_m/a1$value_added_m,d$employee_pct)
equal(100*a1$surplus_m/a1$value_added_m,d$surplus_pct)
omit <- sapply(seq_len(nrow(d)),function(j) share(a1[-j,])-share(a0[-j,]))
equal(omit,d$change_excluding_industry_pp)
s <- read_f("reallocation")
for (u in unique(s$universe)) {
  g <- subset(s,universe==u)
  old <- subset(a0,industry %in% g$industry)
  new <- subset(a1,industry %in% g$industry)
  # Average the two possible orders of updating industry-specific rates and sector weights.
  shifts <- new$compensation_m/new$value_added_m-old$compensation_m/old$value_added_m
  c0 <- weighted.mean(shifts,old$value_added_m)
  c1 <- weighted.mean(shifts,new$value_added_m)
  equal(50*(c0+c1),sum(g$within_pp),nrow(g)*5.01e-7)
  equal(share(new)-share(old)-50*(c0+c1),sum(g$mix_pp),nrow(g)*5.01e-7)
}
m <- read_f("domestic",snap)
b <- read_f("customers")
x <- as.matrix(m[,2:108])
stopifnot(identical(colnames(x),substr(m$product,1,3)),identical(m$product,b$product))
equal(rowSums(x),m$published_total_m,0.00541)
for (outside in c(FALSE,TRUE)) {
  if (outside) diag(x) <- 0
  total <- rowSums(x)
  equal(total,if(outside) b$outside_m else b$intermediate_m)
  equal(100*apply(x,1,max)/total, if(outside) b$outside_largest_pct else b$largest_pct)
  equal(rowSums(x*x)/(total^2), if(outside) b$outside_hhi else b$hhi)
}
op <- read_f("operator",snap)
calc <- read_f("operator")
equal(100*op$operating_income/op$revenue,calc$operating_pct)
equal(op$operating_cash-op$other_ppe-op$real_estate,calc$after_real_estate)
z <- read_f("annual",snap)
sector <- read_f("sectors")
cpi <- read.csv(file.path(snap,"sg-2026-12-22","cpi.csv"),check.names=FALSE)
emp <- read.csv("tables/sg_employment.csv",check.names=FALSE)
for(i in seq_len(nrow(sector))) {
  obs <- sector[i,]
  data <- subset(z,sector==obs$sector & year>=obs$start)
  real <- data$compensation_m/as.numeric(cpi[cpi$DataSeries=="All Items",as.character(data$year)])
  equal(100*(tail(real,1)/real[1]-1),obs$real_compensation_pct)
  equal(100*expm1(sum(log1p(data$productivity_growth_pct[-1]/100))),obs$real_va_worker_pct)
  equal(100*diff((data$compensation_m/data$value_added_m)[c(1,nrow(data))]),obs$employee_pp)
  col <- switch(obs$sector,"Finance & Insurance"="Financial & Insurance Services","Real Estate"="Real Estate Services",obs$sector)
  equal(sum(emp[emp$year>obs$start & emp$year<=2025,col]),obs$net_employment)
}
cat("Verified 107 leave-one-out estimates, four breakdowns, 107 buyer profiles, 26 sector windows and three financial years.\n")
p <- read_f("services",snap)
p <- subset(p, !is.na(establishments) & !is.na(revenue_m) & !is.na(surplus_m))
q <- subset(p,year==2024)
s <- read_f("services")
stopifnot(identical(s$ssic,q$ssic),nrow(q)==207)
for (y in c(2019,2022)) {
 prior <- subset(p,year==y)
 stopifnot(identical(prior$ssic,q$ssic))
 growing <- q$establishments>prior$establishments & q$revenue_m>prior$revenue_m
 falling <- q$surplus_m<prior$surplus_m
 stopifnot(all(growing==as.logical(s[[paste0("more_units_sales_",y)]])),all(falling==as.logical(s[[paste0("lower_surplus_",y)]])))
 cat(y,"to 2024 services with more establishments and sales",sum(growing),"of which surplus declined",sum(growing & falling),"\n")
}
