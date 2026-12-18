class Solution:
    def minSubarray(self, nums: list[int], p: int) -> int:

        n = len(nums)
        Sum = 0

        for num in nums:
            Sum += num % p

        target = Sum % p

        if target == 0:
            return 0

        prev = {0:-1}

        curSum, res = 0, n

        for j in range(n):
            curSum = (curSum + nums[j]) % p
            
            rem = (curSum - target + p) % p

            if rem in prev:
                res = min(res, j-prev[rem])

            prev[curSum] = j

        return res if res < n else -1

        