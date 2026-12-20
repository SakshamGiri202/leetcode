class Solution:
    def generateMatrix(self, n: int) -> list[list[int]]:
        
        res = [[0 for _ in range(n)] for _ in range(n)]

        top, bottom = 0, n-1
        left, right = 0, n-1

        count = 1

        while top <= bottom and left <= right:
                
            # left -> right across top row
            for c in range(left, right+1):
                res[top][c] = count
                count += 1
            top += 1
            
            # top -> bottom across right col

            for r in range(top, bottom+1):
                res[r][right] = count
                count +=1
            right -= 1

            # left -> right across bottom row
            if top <= bottom:
                for c in range(right, left-1, -1):
                    res[bottom][c] = count
                    count +=1
                bottom -=1
            
            # bottom -> top across right col

            if left <= right:
                for r in range(bottom, top-1, -1):
                    res[r][left] = count
                    count +=1
                left +=1

        return res