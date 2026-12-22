class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        resMap = defaultdict(list)

        for s in strs:
            freqMap = defaultdict(int)
            for c in s:
                freqMap[c] += 1
            
            key = tuple(sorted(freqMap.items()))
            resMap[key].append(s)
        
        return list(resMap.values())