class Solution:
    def isToeplitzMatrix(self, matrix: list[list[int]]) -> bool:
        # rows, cols = len(matrix), len(matrix[0])

        # diagonals = defaultdict(list)

        # # looping by topleft to bottom right for diagonal just to take daigonal same elements
        # for r in range(rows):
        #     for c in range(cols):
        #         diagonals[r-c].append(matrix[r][c])

        # # check if all the element int the list are same or not

        # for diag in diagonals.values():
        #     if len(set(diag)) > 1:
        #         return False
        # return True  


        # 2nd approach 

        rows, cols = len(matrix),len(matrix[0])

        for r in range(rows-1):
            for c in range(cols-1):
                if matrix[r][c] != matrix[r+1][c+1]:
                    return False
        return True
      