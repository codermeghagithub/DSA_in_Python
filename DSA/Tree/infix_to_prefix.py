def precedence(op):
    if op == '^':
        return 3
    elif op == '*' or op == '/':
        return 2
    elif op == '+' or op == '-':
        return 1
    else:
        return 0


def infix_to_prefix(exp):

    # Step 1: Reverse expression
    exp = exp[::-1]

    # Step 2: Change brackets
    new_exp = ""
    for ch in exp:
        if ch == '(':
            new_exp += ')'
        elif ch == ')':
            new_exp += '('
        else:
            new_exp += ch

    stack = []
    postfix = ""

    # Step 3: Infix to Postfix
    for ch in new_exp:

        if ch.isalnum():          # Operand
            postfix += ch

        elif ch == '(':
            stack.append(ch)

        elif ch == ')':
            while stack and stack[-1] != '(':
                postfix += stack.pop()
            stack.pop()

        else:                    # Operator
            while stack and precedence(stack[-1]) >= precedence(ch):
                postfix += stack.pop()
            stack.append(ch)

    # Step 4: Pop remaining operators
    while stack:
        postfix += stack.pop()

    # Step 5: Reverse postfix to get prefix
    prefix = postfix[::-1]

    return prefix


exp = input("Enter infix expression: ")
result = infix_to_prefix(exp)

print("Prefix =", result)