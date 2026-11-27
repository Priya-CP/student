vehicle = input("Enter vehicle type: ")
hours = int(input("Enter parking hours: "))

if vehicle == "Two-wheeler":
    rate = 20
elif vehicle == "Four-wheeler":
    rate = 50
elif vehicle == "Heavy vehicle":
    rate = 100
else:
    print("Invalid vehicle type")

fee = hours * rate

print("Vehicle Type:", vehicle)
print("Parking Duration:", hours)
print("Total Parking Fee: Rs.", fee)
