arr = [10, 20, 30, 40, 50]
k = 2

n = len(arr)

k = k % n

result = arr[k:] + arr[:k]

print(result)