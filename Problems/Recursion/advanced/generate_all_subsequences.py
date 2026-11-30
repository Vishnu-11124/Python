def generate_subsequences(nums):
    result = []
    n = len(nums)

    def func(index, subset):
        if index >= n:
            result.append(subset.copy())
            return

        # Include the current element
        subset.append(nums[index])
        func(index + 1, subset)

        # Backtrack
        subset.pop()

        # Exclude the current element
        func(index + 1, subset)

    func(0, [])

    return result


# ----------------------------------------------------------
nums = [1, 2, 3]
print("Result:", generate_subsequences(nums))

# ----------------------------------------------------------
nums = [0]
print("Result:", generate_subsequences(nums))
