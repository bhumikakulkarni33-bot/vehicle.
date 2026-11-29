vehicle_no = input("Enter vehicle number: ")
vehicle = input("Enter vehicle type: ").lower()
hours = int(input("Enter parking hours: "))

rates = {
    "two-wheeler": 20,
    "four-wheeler": 50,
    "heavy vehicle": 100
}

if vehicle in rates and hours >= 0:
    fee = rates[vehicle] * hours
    print("Vehicle Number:", vehicle_no)
    print("Vehicle Type:", vehicle)
    print("Duration:", hours)
    print("Total Fee:", fee)
else:
    print("Invalid input")