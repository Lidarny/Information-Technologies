def second_max(arr):
    if len(arr) < 2:
        return None
    else:
        m1 = float('-inf')
        m2 = float('-inf')
        i = 0
        while i < len(arr):
            if arr[i] > m1:
                m2 = m1
                m1 = arr[i]
                i = i + 1
            else:
                if m2 < arr[i] and arr[i] < m1:
                    m2 = arr[i]
                else:
                    i = i + 1
        else:
            return m2
