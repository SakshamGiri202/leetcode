class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
    
        # bruteforce with tle
        # n = len(nums)

        # count = 0

        # for s in range(n):
        #     for e in range(s, n):
        #         total = 0
        #         for i in range(s, e+1):
        #             total += nums[i]
        #         if total == k:
        #             count += 1

        # return count

        # optimal approach using hashmap

        n = len(nums)

        mp = {0:1}
        res = 0

        curSum  = 0

        for i in range(n):
            curSum += nums[i]

            if (curSum-k) in mp:
                res += mp[curSum-k]
            mp[curSum] = mp.get(curSum, 0) + 1

        return res

        
            