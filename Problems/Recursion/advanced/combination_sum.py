def combinationSum(candidates, target):
    results = []
    n = len(candidates)

    def backtracks(index, total, subset):
        if total == target:
            results.append(subset.copy())
            return
        elif total > target:
            return

        if index >= n:
            return

        sum = total + candidates[index]
        subset.append(candidates[index])
        backtracks(index, sum, subset)

        sum = total
        subset.pop()
        backtracks(index + 1, sum, subset)

    backtracks(0, 0, [])

    return results

# ---------------------------------------------------------
candidates = [2, 3, 6, 7]
target = 7
print("Result:", combinationSum(candidates, target))

# ---------------------------------------------------------
candidates = [2, 3, 5]
target = 8
print("Result:", combinationSum(candidates, target))

# ---------------------------------------------------------
candidates = [2]
target = 1
print("Result:", combinationSum(candidates, target))
