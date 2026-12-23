def twoSum(arr, target):
    lookup = {}
    for i, num in enumerate(arr):
        diff = target - num
        if diff in lookup:
            return [lookup[diff], i]
        lookup[num] = i

    return None


def KadaneSum(arr):
    sum = 0
    result = 0
    for i in range(len(arr)):
        sum = max(sum + arr[i], arr[i])
        result = max(result, sum)

    return result

def containDuplicate(arr):
    lookup = {}
    for i, num in enumerate(arr):
        if num in lookup:
            return True
        lookup[num] = 1
    return False


def main():
    arr = list(map(int, input("Enter array elements: ").split()))
    print(twoSum(arr, 5))
    print(KadaneSum(arr))
    print(containDuplicate(arr))

if __name__ == "__main__":
    main()