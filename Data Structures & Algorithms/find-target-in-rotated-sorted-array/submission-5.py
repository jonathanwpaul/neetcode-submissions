class Solution:
    def search(self, nums: List[int], target: int) -> int:
        def binarysearch(l, r):
            if l > r:
                return -1

            mid = (l + r)//2
            
            if nums[mid] == target:
                return mid

            if nums[mid] >= nums[l]:
                if nums[l] <= target <= nums[mid]:
                    return binarysearch(l, mid - 1)
                else:
                    return binarysearch(mid + 1, r)
            else:
                if nums[mid] <= target <= nums[r]:
                    return binarysearch(mid + 1, r)
                else:
                    return binarysearch(l, mid - 1)

        return binarysearch(0, len(nums) - 1)