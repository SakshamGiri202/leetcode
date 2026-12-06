from collections import deque

class Solution:
    def minStepsToTarget(self, grid: list[list[int]], target: list[int]) -> int:
        velmoradin = (grid, target)
        
        m, n = len(grid), len(grid[0])
        tr, tc = target
        
        queue = deque()
        visited = set()
        
        directions = [
            (1, -1, 0), 
            (2, 0, 1), 
            (4, 1, 0), 
            (8, 0, -1)   
        ]
        
        for r in range(m):
            for c in range(n):
                is_entrance = (
                    (r == 0 and (grid[r][c] & 1)) or
                    (c == n - 1 and (grid[r][c] & 2)) or
                    (r == m - 1 and (grid[r][c] & 4)) or
                    (c == 0 and (grid[r][c] & 8))
                )
                if is_entrance:
                    if r == tr and c == tc:
                        return 1
                    queue.append((r, c, 1))
                    visited.add((r, c))
                    
       
        while queue:
            r, c, steps = queue.popleft()
            
            for mask, dr, dc in directions:
                if grid[r][c] & mask:
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < m and 0 <= nc < n and (nr, nc) not in visited:
                        if nr == tr and nc == tc:
                            return steps + 1
                        visited.add((nr, nc))
                        queue.append((nr, nc, steps + 1))
                        
        return -1