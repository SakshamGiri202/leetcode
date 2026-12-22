class Solution:
    def findDiagonalOrder(self, nums: list[list[int]]) -> list[int]:

        diag = defaultdict(list)
        max_key = 0

        for r in range(len(nums)):
            for c in range(len(nums[r])):

                diag[r+c].append(nums[r][c])
                max_key = max(max_key, r+c)

        
        print(diag)
        
        res = []

        for d in range(max_key+1):
            res.extend(diag[d][::-1])

        return res

            
                