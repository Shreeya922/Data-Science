
# Q12: Farm Activity Log
# Write, append, and analyze farm activity records.

from pathlib import Path

# Create the file path beside this Python script
file_path = Path(__file__).with_name("farm_log.txt")

# Part 1: Create the file and write the original records
with open(file_path, "w", encoding="utf-8") as file:

    file.write("2026-11-01,Tomato,Watering,2\n")
    file.write("2026-11-01,Cauliflower,Weeding,3\n")
    file.write("2026-11-02,Tomato,Fertilizer,1\n")
    file.write("2026-11-03,Cauliflower,Harvest,4\n")


# Part 2: Append today's work
with open(file_path, "a", encoding="utf-8") as file:

    file.write("2026-11-04,Tomato,Harvest,5\n")


# Part 3: Read and analyze the file
hours_per_crop = {}
harvest_days = []

with open(file_path, "r", encoding="utf-8") as file:

    for line in file:

        # Remove newline and split values
        line = line.strip()

        date, crop, activity, hours = line.split(",")

        hours = int(hours)

        # Add hours for each crop
        hours_per_crop[crop] = (
            hours_per_crop.get(crop, 0) + hours
        )

        # Find harvest activities
        if activity == "Harvest":
            harvest_days.append(f"{date} {crop}")


print(f"Hours per crop: {hours_per_crop}")

print(f"Harvest days: {harvest_days}")


# Part 4: Count entries using readlines()
with open(file_path, "r", encoding="utf-8") as file:

    lines = file.readlines()

print(f"Entries in log: {len(lines)}")