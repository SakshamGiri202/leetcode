class Solution:
    def countGoodSubstrings(self, s: str) -> int:
        count = 0

        for i in range(len(s)):
            if len(set(s[i:i+3])) == 3:
                count += 1

        return count