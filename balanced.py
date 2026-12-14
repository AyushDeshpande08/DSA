def is_balanced(expression):

    stack = []

    pairs = {
        ')': '(',
        '}': '{',
        ']': '['
    }

    for ch in expression:

        if ch in "({[":
            stack.append(ch)

        elif ch in ")}]":

            if not stack:
                return False

            top = stack.pop()

            if top != pairs[ch]:
                return False

    return len(stack) == 0


expression = "{[()]}"

if is_balanced(expression):
    print("Balanced")
else:
    print("Not Balanced")