class Solution:
    def reverseWords(self, s: str) -> str:

        line = " ".join(s.split())

        wordsList = s.split()

        print(wordsList)
        
        ans = ''

        for word in wordsList[::-1]:
            
            ans += word+' '

        return ans.strip()

       
            

        
        
            