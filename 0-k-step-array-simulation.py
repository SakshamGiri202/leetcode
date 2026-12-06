class Solution:
    def simulateArray(self, nums: list[int], k: int) -> list[int]:
        n = len(nums)
        current = nums[:]  

        for _ in range(k):
            next_state = current[:]  
            for j in range(n):
                val = current[j]
                if j > 0 and val > current[j - 1]:
                    next_state[j] += 1
                if j < n - 1 and val <= current[j + 1]:
                    next_state[j] -= 1
            current = next_state

        return current