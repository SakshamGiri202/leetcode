class Solution:
    def longestMirrorSubsequence(self, nums: list[int]) -> int:
        n = len(nums)

        prefix = [set() for _ in range(n+1)]
        prefix[0].add((0,0))

        for i in range(n):
            prefix[i+1] = set(prefix[i])

            for length, curr_sum in prefix[i]:
                prefix[i+1].add((length + 1, curr_sum + nums[i]))

        suffix = [set() for _ in range(n+1)]
        suffix[n].add((0,0))

        for i in range(n-1, -1, -1):
            suffix[i] = set(suffix[i+1])
            for length, currSum in suffix[i+1]:
                suffix[i].add((length +1, currSum + nums[i]))
        maxLen = 1

        for i in range(1, n):
            common = prefix[i].intersection(suffix[i])

            for length, _ in common:
                if length > 0:
                    maxLen = max(maxLen, 2*length)

        for i in range(1, n-1):
            common = prefix[i].intersection(suffix[i+1])
            for length, _ in common:
                if length > 0:
                    maxLen = max(maxLen, 2*length+1)

        return maxLen

            