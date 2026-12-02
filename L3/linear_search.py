nums = [10, 25, 30, 45, 50, 60]

t = int(input("Enter the number to search: "))

flag = False
idx = 0

for i in range(len(nums)):
    if nums[i] == t:
        flag = True
        idx = i
        break

if flag == False:
    print("element not found")
else:
    print("element found at:", idx)
