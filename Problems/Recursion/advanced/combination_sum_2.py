def combinationSum(candidates, target):
    results = []
    n = len(candidates)
    candidates.sort()

    def backtracks(index, total, subset):
        if total == 0:
            results.append(subset.copy())
            return
        if total < 0:
            return
        if index >= n:
            return

        for i in range(index, n):
            if i > index and candidates[i] == candidates[i - 1]:
                continue

            subset.append(candidates[i])
            sum = total - candidates[i]
            backtracks(i + 1, sum, subset)
            subset.pop()

    backtracks(0, target, [])

    return results


# ---------------------------------------------------------
candidates = [10, 1, 2, 7, 6, 1, 5]
target = 8
print("Result:", combinationSum(candidates, target))

# ---------------------------------------------------------
candidates = [2, 5, 2, 1, 2]
target = 5
print("Result:", combinationSum(candidates, target))

# ---------------------------------------------------------
candidates = [1, 1, 2, 1, 2]
target = 4
print("Result:", combinationSum(candidates, target))
