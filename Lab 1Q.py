temperature = 30
light = "dark"
motion = True

if temperature > 25:
    print("Turn ON the fan")

if light == "dark":
    print("Turn ON the light")

if motion:
    print("Turn ON the security alarm")
else:
    print("No movement detected")

print("Smart Home Agent Completed")
