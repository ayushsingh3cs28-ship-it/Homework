def merge_intervals(intervals):
    intervals.sort(key=lambda x: x[0])
    merged = []

    for start, end in intervals:
        if not merged or merged[-1][1] < start:
            merged.append([start, end])
        else:
            merged[-1][1] = max(merged[-1][1], end)

    return merged


n = int(input("How many intervals? "))
intervals = []

for _ in range(n):
    start, end = map(int, input("Enter start end: ").split())
    intervals.append([start, end])

print("Merged intervals =", merge_intervals(intervals))
