# Independent weekly stock ledger. R holds all orders by date and recognises
# actual receipts by lag. Python uses a fixed-size ring of scheduled arrivals.
p <- read.csv(gzfile("data/snapshots/stock_panel.csv.gz"))
f <- read.csv("data/snapshots/stock_frame.csv")
accounts <- read.csv("data/snapshots/stock_accounts.csv")
target <- read.csv("tables/stock_results.csv")
cuts <- read.csv("tables/stock_contrasts.csv")
feedback <- read.csv("tables/stock_feedback.csv")
price <- p$median_positive / median(p$median_positive, na.rm=TRUE)
price[is.na(price)] <- 1
observed <- as.matrix(p[, -1])
N <- nrow(observed)
stopifnot(sum(f$lines)==285941, sum(f$orders)==24532, sum(f$requests)==221886,
          sum(f$requests[209:312])==68212, sum(observed[,209:312])==49353,
          all(rowSums(observed[,1:156])>=8), all(rowSums(observed[,1:156]>0)>=4),
          N==2694, sum(rowSums(observed[,209:312])==0)==235,
          sum(accounts$orders)==sum(f$orders),sum(accounts$accounts)==238,
          sum(accounts$test_orders[1:4])==7715,sum(accounts$test_orders)==7837,
          sum(accounts$followed[2:5])==75,sum(accounts$repeat_52w[2:5])==37)

check <- function(a,b) stopifnot(length(a)==length(b), all(abs(a-b)<1e-6))
up <- function(x) ceiling(round(x,9))
features <- function(x,i) {
    lagged <- x[,(i-52):(i-1)]
    cbind(1, lagged[,52], rowMeans(lagged[,49:52]), rowMeans(lagged[,40:52]),
          rowMeans(lagged), rowMeans(lagged>0))
}
ledger <- function(policy,case,y,price,mean52,sd52,croston,ridge,z=1.28,stop_week=312) {
    v <- if (case=="equal_values") rep(1,N) else price
    lead <- if (case=="lead_four") 4 else 2
    carry <- if (case=="high_carry") .52 else .26
    premium <- if (case=="cheap_cover") .05 else .25
    fee <- if (case=="low_order_fee") .025 else .25
    rate <- rowMeans(y[,1:156])
    vol <- sqrt(pmax(rowMeans(y[,1:156]^2)-rate^2,0))
    threshold <- up(2*rate+1.28*sqrt(2)*vol)
    lot <- pmax(1,round(sqrt(104*fee*rate/(v*carry))))
    planned <- matrix(0,N,312)
    visible <- y
    balance <- liquid <- rep(0,N)
    holding <- cover <- place <- 0
    missing <- requested <- warns <- failures <- 0
    for (t in 157:stop_week) {
        liquid <- liquid+planned[,t-lead]
        if (case=="feedback" && t>=209) {
            history <- visible[,(t-52):(t-1)]
            mean52[,t] <- rowMeans(history)
            sd52[,t] <- sqrt(pmax(0,rowMeans(history^2)-mean52[,t]^2))
        }
        mu <- switch(policy, croston=croston[,t],sba=.95*croston[,t],
                     ridge=ridge[,t],mean52[,t])
        sigma <- sd52[,t]
        aim <- switch(policy,
            periodic=if ((t-157)%%4==0) up(6*mu) else 0,
            buffered=if ((t-157)%%4==0) up(6*mu+z*sqrt(6)*sigma) else 0,
            minmax=ifelse(balance<=up(2*mu+1.28*sqrt(2)*sigma),
                          up(6*mu+1.28*sqrt(6)*sigma),0),
            event_eoq=balance+lot*ceiling(pmax(0,threshold+1-balance)/lot),
            up(3*mu+1.28*sqrt(3)*sigma))
        planned[,t] <- pmax(0,aim-balance)
        warning <- liquid<up(mean52[,t]+1.28*sigma)
        demand <- y[,t]
        if (case=="censored" && t>=209)
            demand <- demand+(demand==0 & (seq_len(N)+t-2)%%52==0)
        ship <- pmin(liquid,demand)
        urgent <- demand-ship
        if (case=="feedback" && t>=209) visible[,t] <- ship
        liquid <- liquid-ship
        balance <- balance+planned[,t]-ship
        if (t>=209) {
            lines <- if (policy=="event_eoq") sum(planned[,t]/lot) else sum(planned[,t]>0)
            place <- place+lines*fee
            holding <- holding+sum(v*liquid)*carry/52
            cover <- cover+sum(v*urgent)*premium
            requested <- requested+sum(demand)
            missing <- missing+sum(urgent)
            warns <- warns+sum(warning & urgent==0)
            failures <- failures+sum(!warning & urgent>0)
        }
    }
    if (case=="challenge") return(c(requested,place+holding+cover,1-missing/requested,holding*52/carry/(stop_week-208),place/fee))
    out <- target[target$case==case & target$policy==policy,]
    if (case=="feedback") out <- feedback[feedback$policy==policy,]
    check(c(place,holding,cover,place+holding+cover,1-missing/requested,warns,failures),
          c(out$ordering,out$holding,out$emergency,out$cost,out$fill,
            out$false_alerts,out$missed_alerts))
    c(place+holding,cover/premium)
}

for (batch in 1:2) {
    y <- observed*batch
    work <- do.call(rbind,lapply(53:156,function(i) features(y,i)))
    coef <- solve(crossprod(work)+diag(c(0,rep(1,5))),
                  crossprod(work,as.vector(y[,53:156])))
    mean52 <- sd52 <- croston <- ridge <- matrix(0,N,312)
    amount <- last <- rep(0,N)
    gap <- rep(1,N)
    for (i in 1:312) {
        if (i>=157) {
            train <- y[,(i-52):(i-1)]
            mean52[,i] <- rowMeans(train)
            sd52[,i] <- sqrt(pmax(rowMeans(train^2)-mean52[,i]^2,0))
            ridge[,i] <- pmax(0,features(y,i)%*%coef)
            croston[,i] <- amount/gap
        }
        use <- y[,i]>0
        weight <- ifelse(last[use]==0,1,.1)
        amount[use] <- weight*y[use,i]+(1-weight)*amount[use]
        gap[use] <- weight*(i-last[use])+(1-weight)*gap[use]
        last[use] <- i
    }
    if (batch==1) {
        audit <- read.csv("tables/stock_challenge.csv")
        for(j in seq_len(nrow(audit))) {
            a <- audit[j,]
            check(ledger(a$policy,"challenge",y,price,mean52,sd52,croston,ridge,a$multiplier,a$last),
                  as.numeric(a[4:8]))
        }
        for (policy in feedback$policy)
            ledger(policy,"feedback",y,price,mean52,sd52,croston,ridge)
    }
    for (case in unique(target$case)) {
        if ((case=="double_batch")!=(batch==2)) next
        for (policy in unique(target$policy)) {
            result <- ledger(policy,case,y,price,mean52,sd52,croston,ridge)
            if (case=="central") {
                if (policy=="periodic") base <- result else {
                    parity <- (result[1]-base[1])/(base[2]-result[2])
                    check(parity,cuts$premium_at_parity[cuts$policy==policy])
                }
            }
        }
    }
}
cat("Stock ledger checks passed for all 64 cases, four feedback tests, seven parity points and repeat cohorts.\n")
