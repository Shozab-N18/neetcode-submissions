class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for token in tokens:
            if token.isnumeric():
                stack.append(int(token))
            else:
                op1, op2 = stack.pop(), stack.pop()
                if token == '*':
                    stack.append(op2 * op1)
                elif token == '+':
                    stack.append(op2 + op1)
                elif token == '-':
                    stack.append(op2 - op1)
                elif token == '/':
                    stack.append(op2 // op1)
        return stack[-1]
                