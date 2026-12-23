def bubbleSort(arr):
    n = len(arr)
    swap_count = 0
    for i in range(n-1):
        swapped = False
        for j in range(n - 1 - i):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
                swapped = True
                swap_count += 1
        if not swapped:
            break

        print(f"Swap Count: {swap_count}") if swapped else print("No swapping occured")
        print("Elements of sorted array: \n", arr)

if __name__ == "__main__":
    size = int(input("Enter array size : "))
    arr = list(map(int, input("Enter the array elements:\n ").split(" ")))

    bubbleSort(arr)