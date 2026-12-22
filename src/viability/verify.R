# Recompute balances and metrics from published assumptions, labels and aggregate cells.
snap <- function(x) read.csv(paste0("data/snapshots/viability_",x,".csv"))
tab <- function(x) read.csv(paste0("tables/viability_",x,".csv"))
eq <- function(x,y,e=.0052) stopifnot(all(abs(x-y)<e))
d <- tab("cash")
s <- read.csv("data/metadata/viability_cases.csv",row.names=1)
f <- subset(read.csv("data/snapshots/mobility_fees.csv"),programme=="Statistics" & study=="PT")
t <- tab("hurdles")
m <- pmax(12*t$years - t$training - 6 + t$parallel,0)
fee <- f$fee_sgd[match(t$tier,f$group)]
econ <- fee+t$lost+960*t$shadow+pmax(0,(12*t$years-6)*t$project_gain-100-60*t$shadow)
stopifnot(all(t$earning==m), all(is.na(t$cash)==(m==0)), all(is.na(t$economic)==(m==0)))
ok <- m>0
eq(t$cash[ok],((fee+t$lost)/m)[ok],.000051)
eq(t$economic[ok],(econ/m)[ok],.000051)
# Draw 384 independent vectorised monthly income and cost schedules, without case sampling.
stopifnot(nrow(d)==1920, nrow(t)==960)
for (j in which(d$year==20)) {
  z <- d[j,]
  v <- s[z$case,]
  h <- match(z$strategy,LETTERS)
  earnings <- c(0,v$study,v$job,v$project,v$trade,v$service,v$enterprise,v$project*v$fund_course)[h]
  wait <- c(0,24,6,6,9,6,15,6+12*v$fund_course)[h]+v$delay
  month <- 1:240
  extra <- earnings*(month>wait & (month<=v$window | earnings<0))
  bill <- numeric(240)
  bill[1] <- c(0,10900,200,100,300,100,0,100)[h]
  if (h==2) bill[c(7,13,19)] <- c(1852,4905,4905)
  if (h==8) bill[7] <- v$fund_course*1500
  if (h==6 || h==7) {
    spread <- if (h==6) abs(extra) else 1000
    extra <- extra + spread*v$volatility*(-1)^(month-wait)*(month>wait)
  }
  income <- 4000+extra
  if(h==7) {
    bill[13] <- 5000
    bill[wait+1] <- v$founder_loss
    income[13:wait] <- 0
    if(z$case=="F") {
      income[month>wait+6] <- 0
      income[month>wait+9] <- 4000
    }
  }
  income[month>12 & month<=12+v$jobless] <- 0
  savings <- income-z$expenses
  b <- z$start
  low <- b
  group <- subset(d,strategy==z$strategy & case==z$case & start==z$start & expenses==z$expenses)
  for(k in month) {
    b <- if (b>0) b*(1+v$real_return)^(1/12) else b
    b <- b-bill[k]
    low <- min(low,b,b+savings[k])
    b <- b+savings[k]
    if(k %in% (12*group$year)) {
      x <- group[group$year*12==k,]
      eq(c(x$lowest,x$liquid,x$nominal),c(low,b,b*(1+v$inflation)^(k/12)))
      stopifnot(x$funded==(low>=0),x$months_zero==sum(income[1:k]==0))
    }
  }
}
for (g in split(d,interaction(d$case,d$start,d$year,d$expenses))) {
  eq(g$vs_stay, g$liquid-g$liquid[g$strategy=="A"],.011)
  u <- subset(g,funded==1)
  if(nrow(u)>0) eq(u$regret,max(u$liquid)-u$liquid,.011)
}
e <- snap("energy_loss")
a <- subset(tab("energy_errors"),use=="All")
for (k in a$model) eq(a$mae[a$model==k],sum(e[[k]])/sum(e$n),.000006)
r <- snap("energy_rank")
v <- tab("energy")
for(i in seq_len(nrow(v))){
  g <- subset(r,grouping==v$grouping[i] & start==v$start[i] & end==v$end[i])
  eq(c(sum(g$both)/sum(g$flagged),sum(g$high)/sum(g$n)),c(v$confirmed[i],v$base[i]),.000001)
}
b <- snap("equity")
stopifnot(all(b$opening+b$grant+b$adjustment==b$closing+b$forfeit+b$vested))
w <- tab("owner")
eq(w$after_labour,(w$price-20-w$hours_per_delivery*w$hourly_replacement)*w$deliveries-50-15*w$hourly_replacement)
p <- tab("pairs")
q <- tab("performance")
stopifnot(sum(p$first==p$second)==66,nrow(p)==72)
for(i in seq_len(nrow(q))){
  row <- q[i,]
  target <- if(row$target=="strict") "S" else c("S","C")
  a <- p$first %in% target
  b <- p$second %in% target
  y <- switch(row$reader,first=a,second=b,both=a & b,either=a | b)
  sel <- switch(row$rule,three_words=p$shared>=3,similarity=p$best>=.60,
                no_warning=p$best>=.60 & p$numbers==0 & !nzchar(p$added) & !nzchar(p$removed))
  weight <- if(row$mode=="sample") rep(1,nrow(p)) else p$population/24
  pos <- sum(weight[sel & y])
  eq(c(row$precision,row$recall),c(pos/sum(weight[sel]),pos/sum(weight[y])),.000001)
}
cat("Verified 1920 dated balances, 960 tuition hurdles, aggregate energy errors, ownership and 48 retrieval contrasts.\n")
