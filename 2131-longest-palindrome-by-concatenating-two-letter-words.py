class Solution:
    def longestPalindrome(self, words: list[str]) -> int:

        res = 0
        freq = Counter(words)
        centerUsed = False
        

        for word in words:
            rev = word[::-1]
            

            if rev != word:
                if freq[word] > 0 and freq[rev] > 0:
                    freq[word] -= 1
                    freq[rev] -= 1
                    res += 4
            else:
                if freq[word] >= 2:
                    freq[word] -=2
                    res +=4
                elif freq[word] == 1  and centerUsed == False:
                    freq[word] -= 1
                    res +=2
                    centerUsed = True

        return res


        