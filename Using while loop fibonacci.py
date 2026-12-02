n = int(input("Enter the length of Fibonacci sequence: "))

a, b = 0, 1
i = 0

print("Fibonacci Sequence:")

while i < n:
    print(a, end=" ")
    a, b = b, a + b
    i += 1
