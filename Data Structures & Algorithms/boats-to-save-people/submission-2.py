class Solution:
    def numRescueBoats(self, people: List[int], limit: int) -> int:
        fMap = {}

        for p in people:
            fMap[p] = fMap.get(p, 0) + 1
        
        res = 0
        people.sort()
        print(people)
        for p in people:
            if p not in fMap:
                continue
            comp = limit - p
            while comp > 0:
                print(comp, fMap, res)
                if comp in fMap:
                    res += 1
                    fMap[comp] -= 1
                    fMap[p] -= 1
                    if fMap[comp] == 0: del fMap[comp]
                    if fMap[p] == 0: del fMap[p]
                    break
                comp -= 1
        return res