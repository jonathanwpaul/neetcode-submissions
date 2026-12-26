class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        trips = []
        ns = sorted(nums)
        prev_target = None
        for i in range(len(ns)-2):
            if i > 0 and ns[i] == ns[i-1]:
                continue

            target = -ns[i]
            prev_target = target
            l, r = i + 1, len(ns) - 1

            while l < r:
                csum = ns[l] + ns[r]
                if csum < target:
                    l += 1
                elif csum > target:
                    r -= 1
                else:
                    trips.append([ns[i], ns[l], ns[r]])
                    prev_l = ns[l]
                    prev_r = ns[r]

                    while l < len(nums) and prev_l == ns[l]:
                        l += 1

                    while r > i and prev_r == ns[r]:
                        r -= 1

 
        
        return trips