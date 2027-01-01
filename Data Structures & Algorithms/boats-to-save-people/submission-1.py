class Solution:
    def numRescueBoats(self, people: List[int], limit: int) -> int:
        people.sort()
        res = 0
        for l in range(len(people)):
            r = len(people) - 1
            if people[l] == 0:
                continue
            while r > 0 and (people[r] == 0 or people[l] + people[r] > limit):
                r -= 1
            
            res += 1
            people[l] = people[r] = 0
        return res