class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        currSet = set()
        l = 0
        maxx = 0
        for r in range(len(s)):
            while s[r] in currSet:
                currSet.remove(s[l])
                l += 1
            currSet.add(s[r])
            maxx = max(len(currSet), maxx)
        
        return maxx