
arr = [0, 5, 0, 3, 8, 0, 2]

result = []

for num in arr:
    if num != 0:
        result.append(num)

zeros = len(arr) - len(result)

for i in range(zeros):
    result.append(0)

print(result)
