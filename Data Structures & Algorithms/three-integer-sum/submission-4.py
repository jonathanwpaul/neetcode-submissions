class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        trips = []
        ns = sorted(nums)
        prev_target = None
        for i in range(len(ns)-2):
            if i > 0 and ns[i] == ns[i-1]:
                continue

            target = -ns[i]
            l, r = i + 1, len(ns) - 1

            while l < r:
                csum = ns[l] + ns[r]
                if csum < target:
                    l += 1
                elif csum > target:
                    r -= 1
                else:
                    trips.append([ns[i], ns[l], ns[r]])
                    l += 1
                    while ns[l] == ns[l-1] and l < r:
                        l += 1
 
        
        return trips