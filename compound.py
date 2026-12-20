## T2
import math


principal = 1000
rate = 0.05
years = 10

print(f"{'year':>5}{'annual':>12}{'continuous':>14}")

for year in range(1, years + 1):
    annual = principal*(1+rate)**year
    continuous = principal*math.exp(rate*year)
    print(f"{year:>5}{annual:>12.2f}{continuous:>14.2f}")