def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j+1] = arr[j]
            j -= 1
        arr[j+1] = key

def main():
    arr = [4, 1, 2, 3]
    insertion_sort(arr)
    print(arr)

if __name__ == "__main__":
    main()