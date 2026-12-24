class Solution:
    def maxEqualRowsAfterFlips(self, matrix: list[list[int]]) -> int:

        rows, cols = len(matrix), len(matrix[0])

        maxRow = 0

        for curRow in matrix:
            inverted = [1 if x == 0 else 0 for x in curRow]
            print(inverted)
            count = 0

            for row in matrix:
                if row == curRow or row == inverted:
                    count += 1

            maxRow = max(maxRow, count)
            print(maxRow)

        return maxRow
