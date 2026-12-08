class Solution:
    def longestSubarray(self, nums: list[int]) -> int:

        n = len(nums)

        ws = {}

        count0 = 0

        left = 0
        best =  0

        for right in range(n):
            
            if nums[right] == 0:
                count0 += 1
            
            while count0 > 1:
                if nums[left] == 0:
                    count0 -= 1
                left += 1
            
            best = max(best, right-left)

        return best

