class Solution:
    def is_nice(self, sub:str) -> bool:
        char_set = set(sub)
        return all(ch.swapcase() in char_set for ch in char_set)
    def longestNiceSubstring(self, s: str) -> str:
        
        n = len(s)

        res = ''

        for i in range(n):
            for j in range(i+1, n+1):
                sub = s[i:j]

                if len(sub) > len(res) and self.is_nice(sub):
                    res = sub

        return res

        