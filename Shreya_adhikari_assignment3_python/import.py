
# Q8: Import and Export Summary
# Calculate Nepal's sample import and export statistics.

trade = [
    ("Carpet", "USA", "export", 12.5),
    ("Petroleum", "India", "import", 210.0),
    ("Tea", "India", "export", 8.2),
    ("Pashmina", "UK", "export", 6.1),
    ("Vehicles", "Japan", "import", 45.3),
    ("Cardamom", "India", "export", 9.7)
]

total_exports = 0
total_imports = 0

partners = set()

india_deals = 0

top_export_product = ""
highest_export = 0

# Tuple unpacking
for product, country, kind, value in trade:

    partners.add(country)

    if country == "India":
        india_deals += 1

    if kind == "export":
        total_exports += value

        if value > highest_export:
            highest_export = value
            top_export_product = product

    elif kind == "import":
        total_imports += value

# Trade balance
balance = total_exports - total_imports

print(
    f"Exports: {total_exports:.1f} M USD, "
    f"Imports: {total_imports:.1f} M USD"
)

print(f"Trade balance: {balance:.1f} M USD")

print(f"Top export: {top_export_product} {highest_export}")

print(f"Trading partners: {sorted(partners)}")

# First record and product using indexing
print(f"First record: {trade[0]} -> product: {trade[0][0]}")

print(f"Deals with India: {india_deals}")

# Tuples are immutable.
# trade[0][3] = 15 raises TypeError because tuple values cannot be changed.