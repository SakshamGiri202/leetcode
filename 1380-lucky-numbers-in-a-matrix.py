class Solution:
    def luckyNumbers(self, matrix: list[list[int]]) -> list[int]:
        rows , cols = len(matrix), len(matrix[0])

        # min in rows
        row_min = []
        for i in range(rows):
            minEle = matrix[i][0]
            for j in range(1, cols):
                minEle = min(minEle,matrix[i][j])
            row_min.append(minEle)

        # max in cols
        cols_max = []
        for i in range(cols):
            maxEle = matrix[0][i]
            for j in range(1, rows):
                maxEle = max(maxEle, matrix[j][i])
            cols_max.append(maxEle)

        
        

        print(row_min, cols_max)
        # if rows*cols % 2 == 0:
        #     for r in row_min:
        #         if r in cols_max:
        #             return [r]
        #         else:
        #             return []
        # else:
        for r in row_min:
            if r in cols_max:
                return [r]
            
        return []


        
        


        
        
                