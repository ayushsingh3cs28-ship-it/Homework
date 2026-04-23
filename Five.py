def next_gap(gap):
    if gap <= 1:
        return 0
    return (gap // 2) + (gap % 2)


def merge_without_extra_space(a, b):
    n = len(a)
    m = len(b)

    gap = next_gap(n + m)

    while gap > 0:
        i = 0
        j = gap

        while j < (n + m):
            # get element at i
            if i < n:
                val_i = a[i]
            else:
                val_i = b[i - n]

            # get element at j
            if j < n:
                val_j = a[j]
            else:
                val_j = b[j - n]

            if val_i > val_j:
                if i < n and j < n:
                    a[i], a[j] = a[j], a[i]
                elif i < n and j >= n:
                    a[i], b[j - n] = b[j - n], a[i]
                else:
                    b[i - n], b[j - n] = b[j - n], b[i - n]

            i += 1
            j += 1

        gap = next_gap(gap)

    return a, b


a = list(map(int, input("Enter sorted array A: ").split()))
b = list(map(int, input("Enter sorted array B: ").split()))

a, b = merge_without_extra_space(a, b)

print("Merged A =", a)
print("Merged B =", b)
