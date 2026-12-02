n = int(input("Enter any number: "))

"""
if n == 1, neither prime nor composite
if n is even, number is not prime - False
if n is 2, number is prime - False
"""

if n == 1:
    print("neither prime nor composite")
elif n == 2:
    print(True)
elif n % 2 == 0:
    print(False)
else:
    flag = True
    for i in range(3, n, +2):
        if n % i == 0:
            flag = False
            break

    print(flag)
