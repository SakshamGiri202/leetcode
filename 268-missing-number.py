class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        n = len(nums)

        nums.sort()

        count = 0

        for num in nums:

            if num == count:
                count += 1
            elif num != count:
                return count
            else:
                count += 1
            
        return count
