from functools import reduce

class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefx = []
        p = 1
        for n in nums:
            prefx += [p]
            p *= n

        sufx = [1] * (n:=len(nums))
        output = [1] * n
        p = 1
        for i in range(n - 1, -1, -1):
            sufx[i] = p
            output[i] = p * prefx[i]
            p *= nums[i]
        
        

        return output
        




        