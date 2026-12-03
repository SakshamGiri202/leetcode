class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        
        # 1st bruteforce approach using for loop and with tle
        # vowel = ['a', 'e', 'i', 'o', 'u']
        # n = len(s)

        # maxCount = float('-inf')

        # if n < k:
        #     return -1

        # for i in range(n-k+1):
        #     currCount = 0
        #     for j in range(i, i+k):
        #         if s[j] in s:
        #             if s[j] in vowel:
        #                 currCount += 1
        #             elif s[j] not in vowel:
        #                 currCount += 0
        #         if maxCount < currCount:
        #             maxCount = currCount
        # return maxCount

        vowel = {'a', 'e', 'i', 'o', 'u'}
        n = len(s)

        currCount = sum(1 for ch in s[:k] if ch in vowel)

        maxCount = currCount

        for i in range(k,n):
            if s[i] in vowel:
                currCount += 1
            if s[i-k] in vowel:
                currCount -= 1

            if currCount > maxCount:
                maxCount = currCount
                if maxCount == k:
                    break
        return maxCount
        