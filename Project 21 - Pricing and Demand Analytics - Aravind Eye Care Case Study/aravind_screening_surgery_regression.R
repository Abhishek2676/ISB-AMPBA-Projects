
# ============================================================
# Aravind Eye Hospital: Pricing & Demand Analytics - PART 3
# Author: [Team Member Name Redacted], [Team Member Name Redacted], [Team Member Name Redacted], [Team Member Name Redacted], [Team Member Name Redacted]
# ------------------------------------------------------------
# Requirements:
# - Regress log(total surgeries) on log(free screenings),
#   log(paying screenings), and Year (1977-1991; 1976 excluded).
# - Interpret R-squared, elasticities, % changes, and Year effect.
# - This script is *fully commented* and organized by sections.
# ============================================================

# ---------------------------
# 0) Setup ----
# ---------------------------
# No external packages required. Base R only.

# ---------------------------
# 1) Data entry ----
# ---------------------------
# Exhibit 4: Historical Patient Statistics (1977–1991)
# Columns: Year, Screening (Paying), Surgery (Paying),
#          Screening (Free), Surgery (Free)
# NOTE: 1977 Free surgeries are blank in the case; we treat as 0.
df <- data.frame(
  Year          = c(1977,1978,1979,1980,1981,1982,1983,1984,1985,1986,1987,1988,1989,1990,1991),
  Screen_Paying = c(15381,15781,19687,31334,39470,46435,56540,69419,89441,111546,121828,182274,203907,227243,241643),
  Surg_Paying   = c(  980, 1320, 1612, 2511, 3139, 4216, 4889, 5796, 7194,  8202,  9971, 12702, 15103, 17896, 19511),
  Screen_Free   = c( 2366,18251,47351,65344,75727,79367,101469,103177,153037,164977,180181,232838,290859,338407,327692),
  Surg_Free     = c(    0, 1045, 2430, 5427, 8172, 8747, 11220, 11954, 17586, 19623, 21562, 23635, 25867, 31162, 31979)
)

# Total surgeries
df$Surgery_Total <- df$Surg_Paying + df$Surg_Free

# ---------------------------
# 2) Model specification ----
# ---------------------------
# log-linear demand scaling model
# ln(Surgery_Total) = b0 + b1*ln(Screen_Free) + b2*ln(Screen_Paying) + b3*Year + e
model <- lm(log(Surgery_Total) ~ log(Screen_Free) + log(Screen_Paying) + Year, data = df)

# ---------------------------
# 3) Model summary ----
# ---------------------------
summ <- summary(model)
print(summ)

# Extract R-squared
rsq <- summ$r.squared
cat("\nMultiple R-squared:", round(rsq, 4), "\n")

# ---------------------------
# 4) Elasticities & Impacts ----
# ---------------------------
# In a log-log specification, coefficients are elasticities.
b_free <- coef(model)[["log(Screen_Free)"]]
b_pay  <- coef(model)[["log(Screen_Paying)"]]

cat("\nElasticities (log-log):\n")
cat("  Free-screenings elasticity  =", round(b_free, 4), "\n")
cat("  Paying-screenings elasticity=", round(b_pay, 4), "\n")

# % change in surgeries for a 15% increase in screenings (holding others constant)
pct <- 0.15
delta_pay  <- b_pay  * pct * 100
delta_free <- b_free * pct * 100
cat("\nExpected %Δ Surgeries for +15% in screenings (ceteris paribus):\n")
cat("  +15% Paying screenings ->", round(delta_pay, 2),  "%\n")
cat("  +15% Free screenings   ->", round(delta_free, 2), "%\n")

# ---------------------------
# 5) Year effect ----
# ---------------------------
b_year <- coef(model)[["Year"]]
p_year <- coef(summ)[,"Pr(>|t|)"][["Year"]]
cat("\nYear coefficient:", round(b_year, 6), ";  p-value:", signif(p_year, 3), "\n")
cat("Interpretation: Sign indicates time trend after controlling for screenings.\n")

