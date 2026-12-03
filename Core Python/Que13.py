unit = int(input("Enter units: "))

if unit <= 50:
    bill = unit * 0.50

elif unit <= 150:
    bill = 25 + (unit - 50) * 0.75

elif unit <= 250:
    bill = 100 + (unit - 150) * 1.20

else:
    bill = 220 + (unit - 250) * 1.50

gst = bill * 20 / 100

total = bill + gst

print("Total Electricity Bill:", total)
