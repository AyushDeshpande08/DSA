# write a program to accept array elements from user and write a quick sort function to sort the array element

def partition(arr, low, high):
    if low >= high:
        return

    pivot = arr[low]
    i = low
    j = high

    while i < j:

        while i <= high and arr[i] <= pivot:
            i += 1

        while arr[j] > pivot:
            j -= 1

        if i < j:
            arr[i], arr[j] = arr[j], arr[i]

    arr[low], arr[j] = arr[j], arr[low]

    partition(arr, low, j - 1)
    partition(arr, j + 1, high)


arr = list(map(int, input("Enter elements: ").split()))

partition(arr, 0, len(arr) - 1)

print("Sorted array:", arr)