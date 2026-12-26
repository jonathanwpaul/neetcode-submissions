class Solution:
    def findMin(self, nums: List[int]) -> int:
        def binsearch(l, r):
            print((l, r))
            mid = (l + r)//2
            if l == r:
                return nums[mid]
            if nums[mid] < nums[r]:
                return binsearch(l, mid)
            else:
                return binsearch(mid + 1, r)

        return binsearch(0, len(nums) - 1)