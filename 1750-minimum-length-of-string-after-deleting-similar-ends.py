class Solution:
    def minimumLength(self, s: str) -> int:
        
        n = len(s)
        left = 0
        right = n - 1

        ans = 0

        while left < right and s[left] == s[right]:
            
            ch = s[left]

            while left <= right and s[left] == ch:
                left +=1 
            while left <= right and s[right] == ch:
                right -=1
            

        return right-left+1

