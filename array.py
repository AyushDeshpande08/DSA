arr = [10, 25, 5, 40, 30]

largest = float('-inf')
second = float('-inf')

for num in arr:
    if num > largest:
        second = largest
        largest = num

    elif num != largest and num > second:
        second = num

if second == float('-inf'):
    print("Second largest does not exist")
else:
    print("Second largest:", second)