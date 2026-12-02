fruits = ["Banana", "Apple", "Avocado", "Cherry", "Apricot"]

if len(fruits) == 0:
    print("Invalid")
else:
    answer = fruits[0]
    for i in range(1, len(fruits), +1):
        if fruits[i] > answer:
            answer = fruits[i]
    print(answer)
