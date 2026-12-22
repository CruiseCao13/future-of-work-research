# Separate scalar and matrix checks of selected earnings, cash and ownership calculations.
source_table <- function(key) read.csv(paste0("data/snapshots/ownership_", key, ".csv"))
result <- function(key) read.csv(paste0("tables/ownership_", key, ".csv"))
agree <- function(a,b) stopifnot(length(a)==length(b), all(abs(a-b)<0.00000051))
a <- source_table("firm")
cash <- result("cash")
agree(a$fund_after_wc-a$fund_before_wc,cash$wc_cash)
agree(a$fund_after_wc-a$tax_paid+a$interest_received-a$interest_paid-a$ppe_cash-a$intangibles_cash,
      cash$cash_after_purchases)
den <- mean(a$equity+a$loans+a$leases-a$cash)
agree(a$operating[2]*a$net[2]/a$pbt[2]*100/den,cash$return_proxy_pct[2])
deals <- source_table("transfers")
agree(100*deals$customer_relationships/(deals$assets-deals$liabilities+deals$goodwill),
      result("deals")$relationships_pct)
p <- result("paths")
industry <- read.csv("data/snapshots/markets_accounts.csv")
s <- subset(industry,year==2023)
pos <- match(p$industry,s$industry)
agree(100*s$compensation_m[pos]/s$value_added_m[pos],p$employee_pct)
uk <- source_table("uk")
y <- result("survival")
agree(100*uk$y5/uk$births,y$active_pct_5)
agree(100*(uk$y3-uk$y5)/uk$y3,y$lost_after_three_pct)
csp <- source_table("csp")
n <- csp[csp$start=="Nonemployer",]
agree(100*n$active_at_end[2]/sum(n$total), result("hiring")$pct[3])
m <- source_table("matched")
agree(100*m$nonemployer_to_employer_survived_pct/m$started_nonemployer_pct,
      result("capital")$hired_and_survived_pct_of_nonemployers)
d <- source_table("departures")
agree(d$estimate/(d$ownership_pct/100)/d$comparison_mean*100,result("departures")$scaled_pct)
ca <- source_table("canada")
agree(ca$entry_pct_prior_population/100*100000*ca$from_wages/100,result("flows")$via_pay_per_100k_population)
w <- read.csv("tables/sg_wages.csv")
cost <- function(title,q) w[w$occupation==title,paste0("mthly_gross_wage_",q,"_pctile")]
z <- result("replacement")
for(i in seq_len(nrow(z))) {
    r <- z[i,]
    sales <- cost("technical sales professional",r$wage_percentile)*r$attempts/2
    if(r$deliveries==0) {
        stopifnot(is.na(r$minimum_price))
        agree(-50-sales/r$productive_hours,r$residual)
    } else {
        effort <- cost("statistical officer/data analyst",r$wage_percentile)*r$hours_per_delivery
        needed <- 20 + (50 + sales/r$productive_hours)/r$deliveries + effort/r$productive_hours
        agree(needed,r$minimum_price)
        agree((r$price-needed)*r$deliveries,r$residual)
    }
}
cat("Recomputed owner replacement cases",nrow(z),"and UK survival rows",nrow(y),
    "with checks of accounts, owner transitions and exits.\n")
