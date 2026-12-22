# Write a program to accept array elements from user and perform following
# operations
# a. Create Bubble_Sort Function to sort given array

def bubble_sort(arr):
    n = len(arr)

    for i in range(n):
        for j in range(0, n-i-1):

            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]

    return arr


# Accept array elements from user

n = int(input("Enter number of elements: "))

arr = []

for i in range(n):
    num = int(input("Enter element: "))
    arr.append(num)

print("Original Array:", arr)

bubble_sort(arr)

print("Sorted Array:", arr)
