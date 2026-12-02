
# Q9: Tourist Destinations
# Compare destinations visited by three tour groups.

group_a = {
    "Kathmandu",
    "Pokhara",
    "Chitwan",
    "Lumbini"
}

group_b = {
    "Kathmandu",
    "Pokhara",
    "Everest Base Camp",
    "Bandipur"
}

group_c = {
    "Pokhara",
    "Rara Lake",
    "Lumbini"
}

# A or B: union
a_or_b = group_a | group_b

print(f"A or B: {', '.join(sorted(a_or_b))}")

# Both A and B: intersection
both = group_a & group_b

print(f"Both A and B: {', '.join(sorted(both))}")

# Only A: difference
only_a = group_a - group_b

print(f"Only A: {', '.join(sorted(only_a))}")

# A or B but not both: symmetric difference
not_both = group_a ^ group_b

print(f"A or B, not both: {', '.join(sorted(not_both))}")

# Places visited by all three groups
all_three = group_a & group_b & group_c

print(f"All three groups: {', '.join(sorted(all_three))}")

# Add Bandipur to group C
group_c.add("Bandipur")

# Check membership
print(
    f"Has group C visited Bandipur? "
    f"{'Bandipur' in group_c}"
)

# Count all unique destinations
unique_places = group_a | group_b | group_c

print(f"Unique places: {len(unique_places)}")