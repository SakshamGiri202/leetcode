class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        

        # return len(sorted(s)) == len(sorted(t))
        return sorted(s) == sorted(t) and len(s) == len(t)