class Solution:
    def setZeroes(self, matrix: list[list[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        rows, cols = len(matrix), len(matrix[0])
        dummy = copy.deepcopy(matrix)
        
        for i in range(rows):
            for j in range(cols):
                if dummy[i][j] == 0:
                    for k in range(cols):
                        matrix[i][k] = 0
                    
                    for k in range(rows):
                        matrix[k][j] = 0

       

        

        
        