class Solution:
    def construct2DArray(self, original: list[int], m: int, n: int) -> list[list[int]]:
        
        if len(original) != m*n:
            return []

        matrix = [] 
        for i in range(0,len(original), n):
            matrix.append(original[i:i+n])

        return matrix