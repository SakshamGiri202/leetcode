class Solution:
    def construct2DArray(self, original: list[int], m: int, n: int) -> list[list[int]]:
        
        if len(original) != m*n:
            return []
        
        matrix = [original[i : i + n] for i in range(0, len(original), n)]
        
        return matrix