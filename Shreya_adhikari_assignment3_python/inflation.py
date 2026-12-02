
# Q6: Inflation and GDP Growth
# Calculate future prices and real GDP growth.

def future_price(price, rate, years):
    for year in range(years):
        price = price * (1 + rate / 100)

    return price


# Recursive version
def future_price_rec(price, rate, years):

    # Base case
    if years == 0:
        return price

    # Recursive case
    new_price = price * (1 + rate / 100)

    return future_price_rec(new_price, rate, years - 1)


# Calculate percentage growth
def growth_rate(old, new):
    return ((new - old) / old) * 100


# Part 1: Future momo price
price = future_price(150, 6.5, 5)

print(
    f"Momo plate Rs 150 after 5 years at 6.5%: "
    f"{price:.2f}"
)

# Part 2: Recursive calculation
recursive_price = future_price_rec(150, 6.5, 5)

print(f"Same answer with recursion: {recursive_price:.2f}")


# Part 3: GDP and inflation data
gdp = {
    2021: 36.9,
    2022: 39.5,
    2023: 40.8,
    2024: 42.9
}

inflation = {
    2022: 7.7,
    2023: 5.4,
    2024: 4.1
}

for year in inflation:

    old_gdp = gdp[year - 1]
    new_gdp = gdp[year]

    gdp_growth = growth_rate(old_gdp, new_gdp)

    real_growth = gdp_growth - inflation[year]

    print(
        f"{year}: GDP growth {gdp_growth:.2f}%, "
        f"inflation {inflation[year]}%, "
        f"real growth {real_growth:.2f}%"
    )