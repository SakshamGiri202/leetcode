class Solution:
    def findDiagonalOrder(self, mat: list[list[int]]) -> list[int]:

        if not mat:
            return []

        rows, cols = len(mat), len(mat[0])

        diag = defaultdict(list)

        for r in range(rows):
            for c in range(cols):
                diag[r+c].append(mat[r][c])
        
        print(diag)

        res = []

        for d in range(rows+cols-1):
            if d % 2 == 0:
                res.extend(diag[d][::-1])
            else:
                res.extend(diag[d])

        return res
                

