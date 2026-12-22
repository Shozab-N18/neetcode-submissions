class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        resMap = {}

        for s in strs:
            freqMap = {}
            for c in s:
                freqMap[c] = freqMap.get(c, 0) + 1
            
            key = tuple(sorted(freqMap.items()))
            if key not in resMap.keys():
                resMap[key] = []
            
            resMap[key].append(s)
        
        return list(resMap.values())