
# Q2: Fever and Dengue Screening

# Step 1: Get information from the user

temperature = float(input("Enter body temperature (°C): "))
fever_days = int(input("Enter number of fever days: "))

headache = input("Do you have a headache? (yes/no): ").lower()
joint_pain = input("Do you have joint pain? (yes/no): ").lower()
rash = input("Do you have a rash? (yes/no): ").lower()

# Step 2: Check whether the person has any symptoms

has_symptoms = (
    headache == "yes"
    or joint_pain == "yes"
    or rash == "yes"
)

# Step 3: Apply screening conditions

if temperature >= 38 and fever_days >= 2 and has_symptoms:
    print("High screening concern: Seek medical assessment.")

elif temperature >= 38 and has_symptoms:
    print("Fever with symptoms: Monitor and seek medical advice.")

elif temperature >= 38:
    print("Fever detected: Monitor your temperature.")

else:
    print("No fever detected based on the entered temperature.")

# Step 4: Display the entered information

print("\n--- Screening Summary ---")
print(f"Temperature: {temperature} °C")
print(f"Fever days: {fever_days}")
print(f"Symptoms present: {has_symptoms}")