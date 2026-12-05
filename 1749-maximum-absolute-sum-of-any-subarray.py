class Solution:
    def maxAbsoluteSum(self, nums: list[int]) -> int:
        
        n = len(nums)

        # kadance algorithm for finding max subarray sum
        curSubSum = nums[0]
        maxSubSum = nums[0]
        for i in range(1, n):
            curSubSum = max(nums[i], curSubSum+nums[i])
            maxSubSum = max(maxSubSum, curSubSum)

        #k kadance algorithm for finding min subarray sum
        curSubSum = nums[0]
        minSubSum = nums[0]
        for i in range(1, n):
            curSubSum = min(nums[i], curSubSum+nums[i])
            minSubSum = min(minSubSum, curSubSum)        

        return max(maxSubSum, abs(minSubSum))
