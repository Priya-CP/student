
amount = float(input("Enter purchase amount: "))

if amount < 2000:
    discount = amount * 5 / 100
elif amount <= 5000:
    discount = amount * 10 / 100
else:
    discount = amount * 15 / 100

total = amount - discount
gst = total * 5 / 100
final_amount = total + gst

print("Purchase Amount:", amount)
print("Discount:", discount)
print("Final Amount:", total)
print("GST:", gst)
print("Final Amount with GST:", final_amount)
