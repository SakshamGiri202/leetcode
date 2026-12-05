class Solution:
    def maximumSubarraySum(self, nums: list[int], k: int) -> int:
        # bruteforce method with tle
        
        # n = len(nums)
        # maxSum = 0

        # for i in range(n-k+1):
        #     seen = set()
        #     currSum = 0
        #     for j in range(i, i+k):
        #         if nums[j] in seen:
        #             break
        #         currSum += nums[j]
        #         seen.add(nums[j])
            
        #     if len(seen) == k and currSum > maxSum:
        #         maxSum = currSum 

        # return maxSum

        # optimal approach with sliding approach 

        n = len(nums)
        res, curSum = 0, 0
        seen = set()
        i,j = 0, 0

        while(j < n):
            # check if the nums[j] is already present in our current window nums[i..]
            while nums[j] in seen:
                curSum -= nums[i]
                seen.remove(nums[i])
                i += 1
            curSum += nums[j]
            seen.add(nums[j])

            if (j-i+1) == k:
                res = max(res, curSum)
                curSum -= nums[i]
                seen.remove(nums[i])
                i += 1
            j += 1

        return res