from functools import reduce

class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefx = []
        p = 1
        for n in nums:
            prefx += [p]
            p *= n

        sufx = [1] * (n:=len(nums))
        p = 1
        for i in range(n - 1, -1, -1):
            sufx[i] = p
            p *= nums[i]
        
        output = [1] * n
        for i in range(len(nums)):
            output[i] = sufx[i] * prefx[i]

        return output
        




        