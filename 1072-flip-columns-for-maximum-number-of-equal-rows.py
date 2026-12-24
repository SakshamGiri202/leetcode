class Solution:
    def maxEqualRowsAfterFlips(self, matrix: list[list[int]]) -> int:
        
        # bruteforce with TC- 0(n2)
        # rows, cols = len(matrix), len(matrix[0])

        # maxRow = 0

        # for curRow in matrix:
        #     inverted = [1 if x == 0 else 0 for x in curRow]
        #     print(inverted)
        #     count = 0

        #     for row in matrix:
        #         if row == curRow or row == inverted:
        #             count += 1

        #     maxRow = max(maxRow, count)
        #     print(maxRow)

        # return maxRow


        rows , cols = len(matrix), len(matrix[0])

        table = defaultdict(int)

        for row in matrix:
            rowKaNature = ""

            firstVal = row[0]

            for col in row:
                rowKaNature +=  "S" if col == firstVal else "B"
                
            table[rowKaNature] += 1

            maxRow = 0
            for val in table.values():
                maxRow = max(maxRow, val)

            
        return maxRow
