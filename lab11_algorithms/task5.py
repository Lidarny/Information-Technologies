def max_increasing_len(arr):
    if len(arr) == 0:
        return 0
    else:
        cur = 1
        best = 1
        i = 1
        while i < len(arr):
            while arr[i] > arr[i-1]:
                cur = cur + 1
                best = max(best, cur)
                i = i + 1
            else:
                cur = 1
                best = max(best, cur)
                i = i + 1
        else:
            return best
