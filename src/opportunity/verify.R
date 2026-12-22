# Independent numerical verification with no Python calls.
read <- function(path) read.csv(path, check.names=FALSE, na.strings="")
tab <- function(key) read(paste0("tables/opportunity_", key, ".csv"))
aw <- read("data/snapshots/opportunity_tenders.csv")
single <- subset(aw, status=="Awarded to Suppliers" & lines==1)
stopifnot(!anyDuplicated(aw$tender),sum(aw$lines)==18464,nrow(single)==9294,
          sum(aw$won)==11413,median(single$amount)==474877.5,
          sum(table(single$vendor)[table(single$vendor)>1])==7296)
bb <- tab("backtest")
lk <- tab("retrieval")
current <- match(lk$tender,aw$tender)
prior <- match(lk$prior,aw$tender)
valid <- !is.na(prior)
stopifnot(all(aw$fy[prior[valid]] < aw$fy[current[valid]]),
          all(aw$buyer[prior[valid]] == aw$buyer[current[valid]]))
tokens <- strsplit(aw$tokens, " ",fixed=TRUE)
score <- vapply(which(valid),function(i){
  u <- tokens[[current[i]]]
  v <- tokens[[prior[i]]]
  length(intersect(u,v))/length(union(u,v))
},numeric(1))
stopifnot(max(abs(lk$best[valid]-score))<5.1e-9)
for(i in seq_len(nrow(bb))){
  z <- subset(lk,fy==bb$fy[i] & best>=bb$threshold[i])
  stopifnot(nrow(z)==bb$archive[i],sum(z$same_vendor,na.rm=TRUE)==bb$same_vendor[i])
}
en <- read("data/snapshots/opportunity_energy.csv")
en <- subset(en,vintage==2020 & size %in% c("Large","Small"))
flag <- function(v){
  y <- en[[v]]
  f <- function(x) if(sum(!is.na(x))<20) rep(NA_real_,length(x)) else as.numeric(x>=quantile(x,.75,na.rm=TRUE))
  ave(y,en$size,en[["function"]],FUN=f)
}
first <- flag("2019")
last <- flag("2020")
stopifnot(sum(first*last,na.rm=TRUE)==117,sum(first,na.rm=TRUE)==132)
sim <- tab("simulation")
p <- read("data/metadata/opportunity_paths.csv")
p <- p[match(sim$path,p$path),]
cost <- p$tuition + sim$lost_income + p$hours*sim$hour_value
lag <- p$training+p$search+p$ramp+sim$additional_delay
months <- pmax(0,12*sim$years-lag)
stopifnot(nrow(sim)==1440,all(sim$net_economic==months*sim$uplift-cost))
for(i in seq_len(nrow(sim))) {
  time <- seq_len(12*sim$years[i])
  income <- pmax(time-lag[i],0)*sim$uplift[i]
  recovery <- which(income>=cost[i])[1]
  if(is.na(recovery)) stopifnot(is.na(sim$economic_payback[i])) else stopifnot(recovery==sim$economic_payback[i])
}
f <- tab("funnel")
stopifnot(all(f$economic==f$wins*(f$fee-20)-50-20*(f$attempts/2+f$wins*f$delivery_hours)))
d <- read("tables/comparison_sensitivity.csv")
z <- tab("regret")
d <- d[match(z$nem,d$nem),c("balanced","entry","pay","expansion","observed")]
loss <- apply(d,2,function(v) max(v)-v)
stopifnot(max(abs(apply(loss,1,max)-z$worst_loss))<1e-6)
cat("Opportunity checks passed for decisions, earlier links, energy, cost grid, sales and regret.\n")
