def uniquePaths(m: int, n: int) -> int:
    if m == 1 or n == 1:
        return 1
    k = min(m - 1, n - 1)
    a = m + n - 2
    result = 1
    for i in range(1, k + 1):
        result = result * (a - k + i) // i
    return result
