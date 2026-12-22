# Rebuild the complete grid with period vectors, including non-monotone balances.
x <- read.csv("tables/options_degree.csv", na.strings = "")
stopifnot(nrow(x)==1248, !anyDuplicated(x[1:4]))
for (i in seq_len(nrow(x))) {
  z <- x[i,]
  s <- z$case
  t <- seq_len(12*z$years)
  d <- if(s=="Online slower") 36 else 24
  r <- if(s=="Online zero rate") 0 else if(s=="Online high rate") .06 else .03
  a <- rep(0,length(t))
  if(s=="Local eligible") a[c(1,7,13,19)] <- c(10900,1852,4905,4905) else
    if(s=="International list") a[c(1,7,13,19)] <- 13080 else
      if(s=="Online upfront") a[1] <- 25500 else
        a[seq(1,d,d/12)] <- 1250 * switch(s,"Online 1.50"=1.5,"Online 1.90"=1.9,1.7)
  disc <- exp(-log1p(r)*t/12)
  loss <- 4000*(s=="Online work gap")*(t>=z$first-2 & t<z$first)
  alt <- 500*(s=="Online alternative")*(t>=7)
  time <- sum(disc[t<=d])*20/d*(960*(s=="Online time")+1800*(s=="Online credits"))
  income <- (t>=z$first)*z$gain
  unit <- sum(disc[t>=z$first])
  cost <- sum(disc*(loss+alt)) + sum(a*c(1,head(disc,-1)))
  flows <- cumsum(disc*(income-loss-alt)-a*c(1,head(disc,-1)))
  reserve <- -min(0,cumsum(as.vector(rbind(-a,income-loss))))
  pp <- max(c(z$first-1,which(flows < -1e-8))) + 1
  target <- c(sum(a),sum(loss),reserve,time,tail(flows,1),tail(flows,1)-time,
              if(unit>0) cost/unit else NA,if(unit>0) (cost+time)/unit else NA,
              if(pp<=length(t)) pp else NA)
  observed <- as.numeric(z[5:13])
  stopifnot(all(is.na(observed)==is.na(target)),max(abs(observed-target),na.rm=TRUE)<0.00001)
}
cat("Verified",nrow(x),"fee schedules, reserves, discounted thresholds, NPVs and paybacks.\n")

x <- read.csv("data/processed/gates_new.csv",na.strings="")
y <- subset(x, grepl("^GT-R",source_id) & include==1)
transport <- grepl("rail|transport", y$preferred,ignore.case=TRUE)
transport[is.na(y$preferred)] <- FALSE
z <- read.csv("tables/options_bridge.csv")
stopifnot(nrow(y)==35, sum(transport)==8,sum(transport & y$grade=="E")==4,
          sum(as.logical(z$combined))==5,all(transport==as.logical(z$transport_preferred[match(y$source_id,z$source_id)])))
cat("Transport experience wording and four specialist gaps verified.\n")

b <- read.csv("tables/options_time.csv")
check <- 4*b$weekly_free-b$study_total/26-b$language-b$relationships-b$research-b$practice+
    pmin(b$practice,b$paid_release*2)
stopifnot(nrow(b)==120,all(b$feasible==(check>=0)),max(abs(b$remaining-check))<1e-6)
v <- read.csv("tables/options_regret.csv")
x <- read.csv("tables/options_degree.csv", na.strings="")
for (i in seq_len(nrow(v))) {
    z <- v[i,]
    sc <- subset(x,case=="Online credits" & years==z$years & first==25)
    gain <- switch(z$state,"no gain"=0,"credential opens role"=1000,500)
    g <- sc[sc$gain==gain,]
    amt <- g$cash_npv - g$time_pv*z$hour_value/20
    if(z$state=="early move without degree")
       amt <- amt - 500*sum((1.03)^(-(7:(12*z$years))/12))
    takes <- (amt>0 & z$signal=="perfect") | (amt<=0 & z$signal=="reversed")
    pay <- switch(z$action,work=0,enrol=amt,"test then choose"=amt*takes-4*z$hour_value)
    stopifnot(abs(pay-z$increment)<2e-5,abs(max(0,amt)-pay-z$regret)<2e-5)
}
cat("Verified 120 time budgets and 144 conditional regrets.\n")
