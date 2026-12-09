def combinationSum3(k, n):
    result = []

    def backtrack(last, total, subset):
        if total == n and len(subset) == k:
            result.append(subset.copy())
            return

        if total > n or len(subset) > k:
            return

        for i in range(last, 10):
            sum = total + i
            subset.append(i)
            backtrack(i + 1, sum, subset)
            subset.pop()

    backtrack(1, 0, [])

    return result


# -----------------------------------------------------

k = 3
n = 7
print("Result: ", combinationSum3(k, n))

# -----------------------------------------------------

k = 3
n = 9
print("Result: ", combinationSum3(k, n))
