class Solution:
    def construct2DArray(self, original: list[int], m: int, n: int) -> list[list[int]]:
        
        if len(original) != m*n:
            return []

        matrix =[[0] * n for _ in range(m)] 
        idx = 0

        for i in range(m):
            for j in range(n):
                matrix[i][j] = original[idx]
                idx += 1
        # matrix = [] 
        # for i in range(0,len(original), n):
        #     matrix.append(original[i:i+n])

        return matrix