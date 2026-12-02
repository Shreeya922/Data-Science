
# Q4: Glacier Lake Early Warning
# Monitor lake level and issue warning and danger alerts.

level = 17.2
rise = 0.3

warning_level = 20.0
danger_level = 24.0

warning_sent = False
hour = 0

while level < danger_level:

    hour += 1

    level += rise

    print(f"Hour {hour}: {level:.1f} m")

    # Display warning only once
    if level >= warning_level and not warning_sent:
        print("WARNING: level crossed 20.0 m - alert villages")
        warning_sent = True

    # Increase the hourly rise
    rise += 0.2

    # Safety rule: stop after 48 hours
    if hour >= 48:
        print("Stopped: 48-hour safety limit reached.")
        break

if level >= danger_level:
    print(f"DANGER level reached after {hour} hours - EVACUATE")