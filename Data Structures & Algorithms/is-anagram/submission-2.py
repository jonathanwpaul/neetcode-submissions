class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        counts = dict()
        for c in s:
            if c not in counts:
                counts[c] = 1
            else:
                counts[c] = counts[c] + 1
        
        for c in t:
            if c not in counts:
                return False
            else:
                counts[c] = counts[c] - 1
                if counts[c] <= 0:
                    del counts[c]
        
        return len(counts) == 0
            
        
