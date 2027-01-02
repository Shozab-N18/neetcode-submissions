class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        stack = []

        for a in asteroids:
            if stack and stack[-1] * a < 0:
                diff = abs(stack[-1]) - abs(a)
                if abs(stack[-1]) <= abs(a):
                    stack.pop()
                    if diff: stack.append(diff)
                
            else: stack.append(a)
        
        return stack
