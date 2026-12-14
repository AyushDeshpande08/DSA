arr = [2, 3, 2, 5, 3, 2, 5]

freq = {}

for num in arr:
    if num in freq:
        freq[num] += 1
    else:
        freq[num] = 1

most_frequent = None
max_count = 0

for num in freq:
    if freq[num] > max_count:
        max_count = freq[num]
        most_frequent = num

    elif freq[num] == max_count and num < most_frequent:
        most_frequent = num

print("Most frequent element:", most_frequent)