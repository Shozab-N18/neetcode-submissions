class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        stack = []

        for a in asteroids:
            stack.append(a)
            while len(stack) >= 2 and stack[-2] > 0 and stack[-1] < 0:
                a1, a2 = stack[-1], stack[-2]
                delta = abs(a1) - abs(a2)
                if abs(a2) <= abs(a1):
                    stack.pop()
                    stack.pop()
                    if delta: stack.append(a1)
                else:
                    stack.pop()
            
        return stack
            
