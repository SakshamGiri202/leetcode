class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        curSum = 0
        prefixSumFreq = Counter({0:1})
        totalValidSubarray = 0

        for num in nums:
            curSum += num
            totalValidSubarray += prefixSumFreq[curSum - k]
            prefixSumFreq[curSum] += 1
        
        return totalValidSubarray

    
        