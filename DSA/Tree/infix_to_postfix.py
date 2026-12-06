def precedence(op):
    if op == '^':
        return 3
    elif op == '*' or op == '/':
        return 2
    elif op == '+' or op == '-':
        return 1
    else:
        return 0


def infix_to_postfix(exp):
    stack = []
    postfix = ""

    for ch in exp:

        # Operand
        if ch.isalnum():
            postfix += ch

        # Left parenthesis
        elif ch == '(':
            stack.append(ch)

        # Right parenthesis
        elif ch == ')':
            while stack and stack[-1] != '(':
                postfix += stack.pop()
            stack.pop()      # remove '('

        # Operator
        else:
            while stack and precedence(stack[-1]) >= precedence(ch):
                postfix += stack.pop()
            stack.append(ch)

    # Pop remaining operators
    while stack:
        postfix += stack.pop()

    return postfix


exp = input("Enter infix expression: ")
result = infix_to_postfix(exp)

print("Postfix =", result)