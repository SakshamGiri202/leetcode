class Solution:
    def findAnagrams(self, s: str, p: str) -> list[int]:

        # n = len(s)
        # m = len(p)

        # res = []

        # if n < m:
        #     return []

        # for i in range(n-m+1):
        #     curSub = s[i:i+m]

        #     if sorted(curSub) == sorted(p):
        #         res.append(i)

        # return res

        n, m = len(s), len(p)

        res = []
        
        pCount, sCount = [0] * 26, [0] * 26

        if n < m:
            return []

        
        for i in range(m):
            pCount[ord(p[i]) - ord('a')] += 1
            sCount[ord(s[i]) - ord('a')] += 1

        if pCount == sCount:
            res.append(0)

        
        for i in range(m, n):

            sCount[ord(s[i]) - ord('a')] += 1

            sCount[ord(s[i-m]) - ord('a')] -= 1

            if sCount == pCount:
                res.append(i-m+1)

        return res
