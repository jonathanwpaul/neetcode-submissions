class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # out = [] 

        # for i in range(len(nums)):
        #     product = 1
        #     for j in range(len(nums)):
        #         if i == j:
        #             continue
                
        #         product *= nums[j]
            
        #     out.append(product)
    
        # return out
        # prefix 
        pre = [1]*len(nums)
        for i in range(len(nums)):
            if i == 0:
                pre[i] = 1
            else:
                pre[i] = nums[i - 1] * pre[i - 1]

        suf = [1]*len(nums)
        for i in range(len(nums) - 1, -1, -1):
            if i == len(nums) - 1:
                suf[i] = 1
            else:
                suf[i] = nums[i + 1] * suf[i + 1]
        print(pre)
        print(suf)

        out = [1]* len(nums)
        for i in range(len(nums)):
            out[i] = pre[i]*suf[i]
        
        return out





