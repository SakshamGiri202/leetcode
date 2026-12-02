class Solution:
    def subarraysDivByK(self, nums: list[int], k: int) -> int:
       
        # bruteforce using for loop and tle occured
        # count = 0
        # n = len(nums)

        # for i in range(n):
        #     currSum = 0
        #     for j in range(i,n):
        #         currSum += nums[j]

        #         if currSum %  k == 0:
        #             count += 1

        # return count

        count = 0
        curSum = 0
        remCount = {0:1}

        for num in nums:
            curSum += num
            rem = curSum % k

            count += remCount.get(rem, 0)
            remCount[rem] = remCount.get(rem, 0) + 1

        return count
        
                