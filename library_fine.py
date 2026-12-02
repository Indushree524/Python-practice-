days = int(input("Enter the number of days late: "))

if days <= 0:
    fine = 0
elif days <= 5:
    fine = days * 2
elif days <= 10:
    fine = (5 * 2) + (days - 5) * 3
else:
    fine = (5 * 2) + (days - 5) * 3

print("Total Library Fine = Rs.", fine)
