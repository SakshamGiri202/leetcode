class Solution:
    def shortestPalindrome(self, s: str) -> str:

        """
        in this question we have to find the shortest palindrome by adding character in front of the given string, so we have do so by counting the frequency of each letter and rearranging them accordingly
        """

        length = len(s)

        reversed_string = s[::-1]

        for i in range(length):
            if s[:length-i] == reversed_string[i:]:
                return reversed_string[:i] + s
            
        return ""

        
