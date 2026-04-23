from collections import Counter


def is_subset(a, b):
    countA = Counter(a)

    for x in b:
        if countA[x] == 0:
            return False
        countA[x] -= 1

    return True


a = list(map(int, input("Enter array A: ").split()))
b = list(map(int, input("Enter array B: ").split()))

print("Is B subset of A?", is_subset(a, b))
