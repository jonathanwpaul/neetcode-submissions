class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seqs = {}
        maxLen = 0

        for n in nums:
            if n not in seqs:
                seqs[n] = [n]
            else:
                continue
    
            if n+1 in seqs:
                seqs[n].extend(seqs[n+1])
                for x in seqs[n+1]:
                    seqs[x] = seqs[n]
            if n-1 in seqs:
                seqs[n].extend(seqs[n-1])
                for x in seqs[n-1]:
                    seqs[x] = seqs[n]
            
            if (l:=len(seqs[n])) > maxLen:
                maxLen = l
        
        return maxLen
        


