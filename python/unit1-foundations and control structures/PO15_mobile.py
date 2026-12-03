data = float(input("Enter monthly data usage in GB: "))
if data <= 5:
    bill = data * 10
elif data <= 10:
    bill = data * 15
else:
    bill = data * 20

print("Total Mobile Data Bill:", bill)