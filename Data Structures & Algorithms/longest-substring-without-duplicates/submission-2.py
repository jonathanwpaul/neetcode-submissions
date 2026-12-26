class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) == 0:
            return 0

        a, b = 0, 1
        currentSet = set()
        maxx = 1
        currentSet.add(s[a])
        while b < len(s):
            if s[b] in currentSet:
                currentSet.remove(s[a])
                a += 1
            else:
                currentSet.add(s[b])
                maxx = max(maxx, len(currentSet))
                b += 1

        return maxx