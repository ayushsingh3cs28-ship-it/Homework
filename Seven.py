def common_elements_three_arrays(arr1, arr2, arr3):
    i = j = k = 0
    result = []

    while i < len(arr1) and j < len(arr2) and k < len(arr3):
        if arr1[i] == arr2[j] == arr3[k]:
            if not result or result[-1] != arr1[i]:
                result.append(arr1[i])
            i += 1
            j += 1
            k += 1
        else:
            mn = min(arr1[i], arr2[j], arr3[k])
            if arr1[i] == mn:
                i += 1
            elif arr2[j] == mn:
                j += 1
            else:
                k += 1

    if not result:
        return [-1]
    return result


arr1 = list(map(int, input("Enter arr1 (sorted): ").split()))
arr2 = list(map(int, input("Enter arr2 (sorted): ").split()))
arr3 = list(map(int, input("Enter arr3 (sorted): ").split()))

print("Common elements =", common_elements_three_arrays(arr1, arr2, arr3))
