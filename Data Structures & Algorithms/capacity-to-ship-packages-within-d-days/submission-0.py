class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        l, r = max(weights), sum(weights)
        res = float('inf')

        while l <= r:
            weightCapacity = (l + r) // 2

            time = 1
            currWeight = 0
            for w in weights:
                if w + currWeight <= weightCapacity:
                    currWeight += w
                else:
                    time += 1
                    currWeight = w
                
            if time <= days:
                res = min(res, weightCapacity)
                r = weightCapacity - 1
            else:
                l = weightCapacity + 1
        return res