class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        
        lastWord = s.strip().split(" ")


        return len(lastWord[-1])

            
            