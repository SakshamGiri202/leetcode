class Solution:
    def numberOfSubarrays(self, nums: list[int], k: int) -> int:

        # 1st bruteforce method with tle
        # n = len(nums)
        # res = 0
        # for i in range(n):
        #     oddCount = 0
        #     for j in range(i, n):
        #         if nums[j] % 2 != 0:
        #             oddCount += 1
        #         if oddCount == k:
        #             res += 1
        #         elif oddCount > k:
        #             break

        # return res

        # 2nd approach using prefixSum and hashmap

        res = 0
        oddCount = 0
        prefixCount = {0:1}

        for num in nums:
            oddCount += num % 2
            res += prefixCount.get(oddCount - k, 0)
            prefixCount[oddCount] = prefixCount.get(oddCount, 0) + 1
        return res

