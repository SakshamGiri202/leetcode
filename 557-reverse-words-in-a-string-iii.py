class Solution:
    def reverseWords(self, s: str) -> str:

        listWord = s.split(" ")
        revWord = []

        for word in listWord:
            w = word[::-1]
            revWord.append(w)

        return " ".join(revWord)

        
