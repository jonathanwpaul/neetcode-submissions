from collections import Counter

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        groups = []

        for w in strs: 
            added = False
            counts = Counter(w)

            for g in groups:
                if Counter(g[0]) == counts:
                    g.append(w)
                    added = True

            if not added:
                groups.append([w])

        return groups