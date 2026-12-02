a = int(input("Enter first number"))
b = int(input("Enter second number"))

lcm = 1
max_num = max(a, b)
prod = a * b

for i in range(max_num, prod + 1, +1):
    if i % a == 0 and i % b == 0:
        lcm = i
        break

print(lcm)
