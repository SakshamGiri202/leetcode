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
        # r = [False] * rows
        # c = [False] * cols

        # for i in range(rows):
        #     for j in range(cols):
        #         if matrix[i][j] == 0:
        #             r[i] = True
        #             c[j] = True


        # for i in range(rows):
        #     for j in range(cols):
        #         if r[i] == True or c[j] == True:
        #             matrix[i][j] = 0

        # optimal approach using in-place algo

        firstRowZero = False
        firstColZero = False

        # check first row adn col separately
        for i in range(rows):
            if matrix[i][0] == 0:
                firstColZero = True

        for j in range(cols):
            if matrix[0][j] == 0:
                firstRowZero = True

        for i in range(1,rows):
            for j in range(1,cols):
                if matrix[i][j] == 0:
                    matrix[i][0] = 0
                    matrix[0][j] = 0

        for i in range(1,rows):
            for j in range(1,cols):
                if matrix[i][0] == 0 or matrix[0][j] == 0:
                    matrix[i][j] = 0

        if firstRowZero:
            for j in range(cols):
                matrix[0][j] = 0

        if firstColZero:
            for i in range(rows):
                matrix[i][0] = 0
                
                

        

        
        