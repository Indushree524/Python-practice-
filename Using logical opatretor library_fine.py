days = int(input("Enter the number of days late: "))

if days <= 0:
    fine = 0
elif days >= 1 and days <= 5:
    fine = days * 2
elif days >= 6 and days <= 10:
    fine = 10 + (days - 5) * 3
else:
    fine = 10 + (days - 5) * 3

print("Total Library Fine = Rs.", fine)
