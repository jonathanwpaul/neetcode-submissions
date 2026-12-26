class Solution:
    def minWindow(self, s: str, t: str) -> str:
        window, countT = {}, {}

        for c in t:
            countT[c] = 1 + countT.get(c, 0)

        l = 0
        res, resLen = '', float('inf')
        have = 0
        need = len(countT)
        for r in range(len(s)):
            window[s[r]] = 1 + window.get(s[r], 0)

            if s[r] in countT and countT[s[r]] == window[s[r]]:
                have += 1
            
            while have == need:
                res = s[l:r+1] if r - l + 1 < resLen else res
                resLen = len(res)

                
                if s[l] in countT and countT[s[l]] == window[s[l]]:
                    have -= 1
                    
                window[s[l]] -= 1
                l += 1

        return res if resLen < float('inf') else ''

        