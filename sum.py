arr = [2, 7, 11, 15]
target = 9

seen = {}

for i in range(len(arr)):
    num = arr[i]

    complement = target - num

    if complement in seen:
        print([seen[complement], i])
        break

    seen[num] = i