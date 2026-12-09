class Solution:
    def firstUniqChar(self, s: str) -> int:

        n = len(s)

        count = {}

        for ch in s:
            count[ch] = count.get(ch, 0) + 1

        print(count)

        for i in range(n):
            if count[s[i]] == 1:
                return i

        return -1