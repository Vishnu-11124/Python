def generate_subsequences(nums):
    result = []
    n = len(nums)

    def func(index, total):
        if index >= n:
            result.append(total)
            return

        # Include the current element
        sum = total + nums[index]
        func(index + 1, sum)

        # Backtrack
        sum = total
        # Exclude the current element
        func(index + 1, sum)

    func(0, 0)

    return result

# ----------------------------------------------------------
nums = [1, 2, 3]
print("Result:", generate_subsequences(nums))

# ----------------------------------------------------------
nums = [0]
print("Result:", generate_subsequences(nums))

# ----------------------------------------------------------
nums = [5, 9, 3]
print("Result:", generate_subsequences(nums))
