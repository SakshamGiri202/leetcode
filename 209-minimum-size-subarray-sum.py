class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        left = 0

        best = float('inf')

        windowState = 0

        for right in range(len(nums)):
            windowState += nums[right]

            print(windowState)

            while windowState >= target:
                best = min(best, right-left+1)
                windowState -= nums[left]
                left += 1

        return best if best != float('inf') else 0