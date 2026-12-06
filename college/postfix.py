
def precedence(op):
    if op == '+' or op == '-':
        return 1
    elif op == '*' or op == '/':
        return 2
    elif op == '^':
        return 3
    return 0


def infix_to_postfix(exp):
    stack = []
    postfix = ""

    for ch in exp:

        if ch.isalnum():
            postfix += ch

        elif ch == '(':
            stack.append(ch)

        elif ch == ')':
            while stack[-1] != '(':
                postfix += stack.pop()
            stack.pop()

        else:
            while stack and precedence(stack[-1]) >= precedence(ch):
                postfix += stack.pop()
            stack.append(ch)

    while stack:
        postfix += stack.pop()

    return postfix


exp = "A+B*C"

print("Infix Expression :", exp)
print("Postfix Expression :", infix_to_postfix(exp))


# def evaluate_postfix(exp):
#     stack = []

#     for ch in exp:

#         if ch.isdigit():
#             stack.append(int(ch))

#         else:
#             b = stack.pop()
#             a = stack.pop()

#             if ch == '+':
#                 stack.append(a + b)

#             elif ch == '-':
#                 stack.append(a - b)

#             elif ch == '*':
#                 stack.append(a * b)

#             elif ch == '/':
#                 stack.append(a / b)

#             elif ch == '^':
#                 stack.append(a ** b)

#     return stack.pop()


# postfix = "23*5+"

# print("Postfix Expression :", postfix)
# print("Result :", evaluate_postfix(postfix))