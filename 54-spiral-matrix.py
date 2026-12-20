class Solution:
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:
        
        res = []

        if not matrix:
            return []

        top, bottom = 0, len(matrix) - 1
        left, right = 0, len(matrix[0]) - 1

        while top <= bottom and left <= right:

            # traverse from left -> right along top row
            for c in range(left, right+1):
                res.append(matrix[top][c])
            top += 1

            # traverse  from top -> bottom across left col
            for r in range(top, bottom+1):
                res.append(matrix[r][right])
            right -= 1
            

            # traverse from right -> left across bottom row
            if top<= bottom:
                for c in range(right, left-1,-1):
                    res.append(matrix[bottom][c])
                bottom -= 1

            if left <= right:
                for r in range(bottom, top-1,-1):
                    res.append(matrix[r][left])
                left += 1

        return res