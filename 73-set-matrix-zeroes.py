class Solution:
    def setZeroes(self, matrix: list[list[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """

        # brute force method using extra space

        rows, cols = len(matrix), len(matrix[0])
        # dummy = copy.deepcopy(matrix)
        
        # for i in range(rows):
        #     for j in range(cols):
        #         if dummy[i][j] == 0:
        #             for k in range(cols):
        #                 matrix[i][k] = 0
                    
        #             for k in range(rows):
        #                 matrix[k][j] = 0

        # better approach without using extra space
        r = [False] * rows
        c = [False] * cols

        for i in range(rows):
            for j in range(cols):
                if matrix[i][j] == 0:
                    r[i] = True
                    c[j] = True


        for i in range(rows):
            for j in range(cols):
                if r[i] == True or c[j] == True:
                    matrix[i][j] = 0

       

        

        
        