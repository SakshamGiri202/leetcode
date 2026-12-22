class Solution:
    def convertToTitle(self, columnNumber: int) -> str:

        """
        if colnumber is from 1 to 26 then return crossponding character (A-Z)
        and if colnumber is from 27 to 53 then return crossponding (AA-AZ)
        and if colnumber is from 54 to 80 then return crossponding (BA-BZ)  
        and so on
        """

        res = []

        while columnNumber > 0:
            columnNumber -= 1
            rem = columnNumber % 26
            res.append(chr(ord('A')+rem))
            columnNumber //= 26

        return "".join(res[::-1])
