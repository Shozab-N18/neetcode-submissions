class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        mapper = {
            ")": "(",
            "]": "[",
            "}": "{"
        }

        for c in s:
            if c in "{[(":
                stack.append(c)
            else:
                if not stack or mapper[c] != stack[-1]:
                    return False
                else: stack.pop()
        return len(stack) == 0