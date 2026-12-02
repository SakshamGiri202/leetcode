class Solution:
    def checkSubarraySum(self, nums: list[int], k: int) -> bool:
        n = len(nums)

        mp = {0:-1}
        Sum = 0

        for i in range(n):
            Sum += nums[i]

            rem = Sum % k

            if rem in mp:
                if i - mp[rem] >= 2:
                    return True
            else:
                mp[rem] = i

        return False