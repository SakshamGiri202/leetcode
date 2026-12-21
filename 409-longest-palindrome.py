class Solution:
    def longestPalindrome(self, s: str) -> int:
        
        n = len(s)

        mp = {}

        count = 0

        hasOdd = False

        if n == 1:
            return 1

        for i in range(n):
            mp[s[i]] = mp.get(s[i], 0) + 1

        print(mp)

        for key, val in mp.items():
            if val % 2 == 0:
                count += val
            else:
                count += val - 1
                hasOdd = True

        if hasOdd:
            count += 1
        
        return count
