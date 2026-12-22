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
