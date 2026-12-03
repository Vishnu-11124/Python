def generate_subsequences(nums, target):

    n = len(nums)

    def solve(index, total):
        if total == target:
            return 1
        elif index >= n or total > target:
            return 0

        sum = total + nums[index]
        pick = solve(index + 1, sum)

        # Backtrack

        sum = total
        not_pick = solve(index + 1, sum)
        return pick + not_pick

    return solve(0, 0)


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
target = 9
print("Result:", generate_subsequences(nums, target))
