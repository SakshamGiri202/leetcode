class Solution:
    def minimumDifference(self, nums: list[int], k: int) -> int:
        
        n = len(nums)
        nums.sort()

        minDiff = float('inf')

        if k == 1:
            return 0

        for i in range(n-k+1):
            diff = nums[i+k-1] - nums[i]
            
            if diff < minDiff:
                minDiff = diff

        return minDiff