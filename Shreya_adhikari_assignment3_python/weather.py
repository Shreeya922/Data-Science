
# Q7: Weekly Weather and Rainfall Report
# Analyze weekly temperatures and rainfall.

temps = [18.5, 21.0, 22.4, 19.8, 24.1, 25.3, 20.2]

rain = [0, 12.5, 70.2, 118.0, 3.4, 0, 66.0]

# Average temperature
average = sum(temps) / len(temps)

print(f"Average temperature: {average:.2f} C")

# Hottest temperature and day
hottest = max(temps)

hottest_day = temps.index(hottest) + 1

print(f"Hottest: {hottest} C on day {hottest_day}")

# Sorted temperatures without changing original list
print(f"Sorted: {sorted(temps)}")

# Last three days
print(f"Last 3 days: {temps[-3:]}")

# Days above average
days_above_average = [
    day + 1
    for day, temp in enumerate(temps)
    if temp > average
]

print(f"Days above average: {days_above_average}")

# Heavy rainfall days
heavy_rain_days = [
    day + 1
    for day, amount in enumerate(rain)
    if amount >= 64.5
]

print(f"Heavy rain days (>= 64.5 mm): {heavy_rain_days}")

# Count dry days
dry_days = rain.count(0)

# Total rainfall
total_rain = sum(rain)

print(f"Dry days: {dry_days} | total rain: {total_rain:.1f} mm")

# Add day 8
temps.append(23.0)
rain.append(80.5)

print(
    f"After adding day 8: {len(temps)} days, "
    f"wettest: {max(rain):.1f} mm"
)