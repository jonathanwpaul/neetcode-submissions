class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        mapping = {}
        for s in strs:
            k = ''.join(sorted(s))
            if k in mapping:
                mapping[k] = mapping[k] + [s]
            else:
                mapping[k] = [s]
        
        return [list(v) for v in mapping.values()]


