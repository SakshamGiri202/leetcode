class Solution:
    def rotate(self, matrix: list[list[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        rows, cols = len(matrix), len(matrix[0])

        for r  in range(rows):
            for c in range(r, rows):
                matrix[r][c], matrix[c][r] = matrix[c][r], matrix[r][c]

        print(matrix)

        for r in range(rows):
            matrix[r].reverse()