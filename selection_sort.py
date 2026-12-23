def selectionsort(arr):
    for i in range(0, len(arr)):
        min_ind = i
        for j in range(i+1, len(arr)):
            if(arr[min_ind] > arr[j]):
                min_ind = j
        
        if(min_ind != i):
            arr[i], arr[min_ind] = arr[min_ind], arr[i]


def main():
    arr = input("Enter the array elements: ")
    arr = [int(x) for x in arr.split()]
    selectionsort(arr)
    print("Sorted array:", ' '.join(map(str, arr)))
if __name__ == "__main__":
    main()



