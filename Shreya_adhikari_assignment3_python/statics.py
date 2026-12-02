
# Q10: Mobile Legend Hero Statistics
# Calculate hero win rates and group heroes by role.

heroes = {
    "Layla": {
        "role": "Marksman",
        "matches": 40,
        "wins": 26
    },
    "Tigreal": {
        "role": "Tank",
        "matches": 25,
        "wins": 12
    },
    "Gusion": {
        "role": "Assassin",
        "matches": 32,
        "wins": 21
    },
    "Miya": {
        "role": "Marksman",
        "matches": 18,
        "wins": 8
    }
}

best_hero = ""
best_rate = 0

# Calculate and print win rates
for name, details in heroes.items():

    win_rate = details["wins"] / details["matches"] * 100

    print(
        f"{name:8} {details['role']:9} "
        f"win rate {win_rate:.1f}%"
    )

    if win_rate > best_rate:
        best_rate = win_rate
        best_hero = name

print(f"Best hero: {best_hero} ({best_rate:.1f}%)")

# Update Layla's matches and wins
heroes["Layla"]["matches"] += 1
heroes["Layla"]["wins"] += 1

# Add Franco
heroes["Franco"] = {
    "role": "Tank",
    "matches": 5,
    "wins": 3
}

# Group heroes by role
grouped_heroes = {}

for name, details in heroes.items():

    role = details["role"]

    # Create a list if this role does not exist
    grouped_heroes.setdefault(role, [])

    grouped_heroes[role].append(name)

# Print grouped heroes
for role, names in grouped_heroes.items():
    print(f"{role}: {names}")

print(f"Layla now: {heroes['Layla']}")