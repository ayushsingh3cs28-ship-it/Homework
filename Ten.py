def triplet_sum(arr, target):
    arr.sort()
    n = len(arr)

    for i in range(n - 2):
        left = i + 1
        right = n - 1

        while left < right:
            s = arr[i] + arr[left] + arr[right]
            if s == target:
                return True
            elif s < target:
                left += 1
            else:
                right -= 1

    return False


arr = list(map(int, input("Enter array elements: ").split()))
target = int(input("Enter target sum: "))

print("Triplet exists?", triplet_sum(arr, target))
