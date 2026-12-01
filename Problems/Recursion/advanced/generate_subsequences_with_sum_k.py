# def generate_subsequences(nums, target):
#     result = []
#     n = len(nums)

#     def func(index, subset):
#         if index >= n:
#             if sum(subset) == target:
#                 result.append(subset.copy())
#             return

#         # Include the current element
#         subset.append(nums[index])
#         func(index + 1, subset)

#         # Backtrack
#         subset.pop()

#         # Exclude the current element
#         func(index + 1, subset)

#     func(0, [])

#     return result


def generate_subsequences(nums, target):
    result = []
    n = len(nums)

    def solve(index, total, subset):
        if total == target:
            result.append(subset.copy())
            return
        elif index >= n or total > target:
            return

        subset.append(nums[index])
        sum = total + nums[index]
        solve(index + 1, sum, subset)

        # Backtrack
        value = subset.pop()
        sum = sum - value
        solve(index + 1, sum, subset)

    solve(0, 0, [])

    return result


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
