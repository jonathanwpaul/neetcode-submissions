class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
            counts = {}
            for n in nums:
                if n in counts:
                    counts[n] += 1
                else:
                    counts[n] = 1
            
            return [x[0] for x in sorted(counts.items(), key=lambda x: x[1], reverse = True)[0:k]]