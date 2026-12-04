def generate_parentheses(n):
    result = []
    brackets = [""] * (2 * n)

    def backtrack(index, total, brackets):
        if index >= len(brackets):
            if total == 0:
                result.append("".join(brackets))
            return

        if total > len(brackets) // 2:
            return
        elif total < 0:
            return

        brackets[index] = "("
        sum = total + 1
        backtrack(index + 1, sum, brackets)
        brackets[index] = ")"
        sum = total - 1
        backtrack(index + 1, sum, brackets)

    backtrack(0, 0, brackets)

    return result


# ------------------------------------------------

print(
    generate_parentheses(3)
)  # Output: ['((()))', '(()())', '(())()', '()(())', '()()()']

# ------------------------------------------------

print(generate_parentheses(1))  # Output: ['()']

# ------------------------------------------------

print(generate_parentheses(2))  # Output: ['(())', '()()']
