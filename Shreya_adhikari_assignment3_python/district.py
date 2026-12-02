
# Q14: District Risk Dashboard
# Analyze flood and fire risks using JSON and exception handling.

import json
from pathlib import Path

folder = Path(__file__).parent

input_file = folder / "districts.json"
output_file = folder / "risk_summary.json"

# Given district data
districts = [
    {
        "name": "Sunsari",
        "rain_mm": 145,
        "temp_c": 31,
        "humidity": 85
    },
    {
        "name": "Dang",
        "rain_mm": 10,
        "temp_c": 36,
        "humidity": 22
    },
    {
        "name": "Kaski",
        "rain_mm": "NA",
        "temp_c": 24,
        "humidity": 70
    },
    {
        "name": "Jumla",
        "rain_mm": 5,
        "temp_c": 12
    },
    {
        "name": "Chitwan",
        "rain_mm": 70,
        "temp_c": 33,
        "humidity": 28
    }
]

# Part 1: Save the data into districts.json
with open(input_file, "w", encoding="utf-8") as file:

    json.dump(districts, file, indent=4)


# Part 2: Load the JSON file
try:

    with open(input_file, "r", encoding="utf-8") as file:

        districts = json.load(file)

    risk_results = []

    # Part 3: Analyze each district
    for district in districts:

        name = district.get("name", "Unknown")

        try:

            # Convert rainfall into a number
            rain = float(district["rain_mm"])

            # Get temperature and humidity
            temperature = float(district["temp_c"])
            humidity = float(district["humidity"])

            # Calculate flood risk
            if rain >= 100:
                flood_risk = "High"
            elif rain >= 50:
                flood_risk = "Medium"
            else:
                flood_risk = "Low"

            # Calculate fire risk
            if temperature > 30 and humidity < 30:
                fire_risk = "High"
            else:
                fire_risk = "Low"

            # Store the result
            result = {
                "district": name,
                "flood_risk": flood_risk,
                "fire_risk": fire_risk
            }

            risk_results.append(result)

            print(result)

        except ValueError:
            print(
                f"Skipped {name}: rain value "
                f"{district['rain_mm']!r} is not a number"
            )

        except KeyError as error:
            print(f"Skipped {name}: missing {str(error)}")

    # Part 4: Save valid results into another JSON file
    with open(output_file, "w", encoding="utf-8") as file:

        json.dump(risk_results, file, indent=4)

    print(
        f"Saved {len(risk_results)} districts to risk_summary.json"
    )

except FileNotFoundError:
    print("Error: districts.json file was not found.")

except json.JSONDecodeError:
    print("Error: districts.json contains invalid JSON.")