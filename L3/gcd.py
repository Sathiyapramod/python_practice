a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

while b != 0:
    a, b = b, a % b
    # temp = a % b
    # a = b
    # b = temp

print(a)
