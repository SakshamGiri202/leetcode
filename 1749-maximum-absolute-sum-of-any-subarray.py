class Solution:
    def kadane_max(self, nums:list[int], n:int)->int:
        summ = nums[0]
        maxSum = nums[0]
        for i in range(1,n):
            summ = max(summ+nums[i], nums[i])
            maxSum = max(maxSum,summ)
        return maxSum

    def kadane_min(self, nums:list[int], n:int)->int:
        summ = nums[0]
        minSum = nums[0]
        for i in range(1,n):
            summ = min(summ+nums[i], nums[i])
            minSum = min(minSum,summ)
        return minSum

    def maxAbsoluteSum(self, nums: list[int]) -> int:
        n = len(nums)

        minSum = self.kadane_max(nums, n)
        maxSum = self.kadane_min(nums, n)

        return max(abs(maxSum), abs(minSum))

        