class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        lu = set(nums)
        visited = set()

        max_length = 0

        for n in nums:
            if n in visited:
                continue
            visited.add(n)

            nextVal = n + 1

            if n - 1 not in lu:
                this_length = 1
                while nextVal in lu:
                    nextVal = nextVal + 1
                    this_length += 1
                    
                max_length = max(max_length, this_length)

        return max_length

             

