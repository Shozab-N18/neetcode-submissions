class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if s == "":
            return ""

        freqT = {}

        for c in t:
            freqT[c] = freqT.get(c, 0) + 1
        
        needed = freqT.copy()
        missing = len(t)
        minW = ""
        
        l, r = 0, 0
        
        while r < len(s):
            if s[r] in needed:
                if needed[s[r]] > 0:    
                    missing -= 1
                needed[s[r]] -= 1
            while missing == 0:
                if not minW or (r - l + 1) < len(minW):
                    minW = s[l:r+1]

                if s[l] in needed:
                    needed[s[l]] += 1
                    if needed[s[l]] > 0:
                        missing += 1
                l+= 1
            
            r += 1
        return minW