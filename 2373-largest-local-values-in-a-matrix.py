class Solution:
    def largestLocal(self, grid: list[list[int]]) -> list[list[int]]:

        rows, cols = len(grid), len(grid[0])

        dummy_mtx = [[0 for _ in range(cols-2)] for _ in range(rows-2)]

        k = 3

        for i in range(rows-k+1):
            for j in range(cols-k+1):

                maxVal = grid[i][j]

                for r in range(i, i+k):
                    for c in range(j, j+k):
                        maxVal = max(maxVal, grid[r][c])
                    
                dummy_mtx[i][j] = maxVal
        
        return dummy_mtx

