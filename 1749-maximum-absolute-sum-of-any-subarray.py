class Solution:
    def kadane_max(self, nums:list[int], n:int)-> int:
        summ = nums[0]
        maxSum = nums[0]
        for x in nums[1:]:
            summ = max(x,summ+x)
            maxSum = max(maxSum, summ)

        return maxSum 

    def kadane_min(self, nums:list[int], n:int)-> int:
        summ = nums[0]
        minSum = nums[0]
        for x in nums[1:]:
            summ = min(summ+x, x)
            minSum = min(minSum, summ)

        return minSum
                  
    def maxAbsoluteSum(self, nums: list[int]) -> int:
        
        n = len(nums)

        maxVal = self.kadane_max(nums,n)
        minVal = self.kadane_min(nums, n)

        return max(abs(maxVal), abs(minVal))