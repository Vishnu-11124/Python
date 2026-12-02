def generate_subsequences(nums, target):
    result = []
    n = len(nums)

    def solve(index, total, subset):
        if total == target:
            result.append(subset.copy())
            return True
        elif index >= n or total > target:
            return False

        subset.append(nums[index])
        sum = total + nums[index]
        if solve(index + 1, sum, subset):
            return True

        # Backtrack
        subset.pop()
        sum = total
        return solve(index + 1, sum, subset)

    return solve(0, 0, [])


# ----------------------------------------------------------
nums = [1, 2, 3]
target = 4
print("Result:", generate_subsequences(nums, target))

# ----------------------------------------------------------
nums = [0]
target = 0
print("Result:", generate_subsequences(nums, target))

# ----------------------------------------------------------

nums = [4, 9, 5]
target = 11
print("Result:", generate_subsequences(nums, target))
