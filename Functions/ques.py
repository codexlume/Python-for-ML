def conver_to_seconds(minutes):
    return minutes * 60
duration = int(input("Enter The duration in mionutes: "))

result = conver_to_seconds(duration)

print("Total Seconds: " ,result)