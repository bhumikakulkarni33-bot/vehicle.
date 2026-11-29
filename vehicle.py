vehicle = input("Enter vehicle type: ").lower()
hours = int(input("Enter parking duration in hours: "))

if vehicle == "two-wheeler":
    rate = 20
elif vehicle == "four-wheeler":
    rate = 50
elif vehicle == "heavy vehicle":
    rate = 100
else:
    rate = 0

if rate == 0:
    print("Invalid vehicle type")
else:
    fee = rate * hours
    print("Vehicle Type:", vehicle)
    print("Parking Duration:", hours)
    print("Total Parking Fee: Rs.", fee)