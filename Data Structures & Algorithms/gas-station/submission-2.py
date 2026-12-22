class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        n = len(gas)
        
        for i in range(n):
            fuel = 0
            valid = True
            for step in range(n):
                j = (i + step) % n
                fuel += gas[j] - cost[j]
                if fuel < 0:
                    valid = False
                    break
            if valid:
                return i
        return -1
                
