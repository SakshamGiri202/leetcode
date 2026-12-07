class Solution:
    def totalFruit(self, fruits: list[int]) -> int:
        n = len(fruits)

        # windowState = defaultdict(int)
        windowState = {}
        left = 0
        count = 0

        for right in range(n):

            # windowState[fruits[right]] += 1
            windowState[fruits[right]] = windowState.get(fruits[right], 0) + 1

            while len(windowState) > 2:

                windowState[fruits[left]] -= 1
                if windowState[fruits[left]] == 0:
                    del windowState[fruits[left]]

                left += 1
            
            count = max(count, right-left+1)

        return count

                
        
        
        


