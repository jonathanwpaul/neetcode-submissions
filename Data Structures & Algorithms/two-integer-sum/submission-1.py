class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        opposites = dict()
        for i,n in enumerate(nums):
            key = target - n
            if key in opposites:
                return [opposites[key], i]
            else:
                opposites[n] = i

                

        