class Solution:
    def minOperations(self, nums: list[int]) -> int:
        parent = {}

        def find(x):
            if parent.setdefault(x,x) != x:
                parent[x] = find(parent[x])
            return parent[x]
    
        def union(x,y):
            rootX, rootY = find(x), find(y)
            if rootX != rootY:
                parent[rootX] = rootY
                return 1
            return 0
    
        optx =  0
    
        n = len(nums)
    
        for i in range(n//2):
            optx += union(nums[i], nums[n-1-i])
    
        return optx