left = [1, 3, 4, 6, 7, 9]
right = [1, 2, 4, 5]

result = []

for i in range(0, len(left), +1):
    if left[i] in right:
        result.append(left[i])

print(result)
