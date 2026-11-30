class Solution:
    def bestClosingTime(self, customers: str) -> int:
        n = len(customers)

        prefixSum = [0] * (n+1)
        suffixSum = [0] * (n+1)

        for i in range(n):
            prefixSum[i+1] = prefixSum[i]
            if customers[i] == 'N':
                prefixSum[i+1] += 1
        
        for i in range(n-1, -1, -1):
            suffixSum[i] = suffixSum[i+1]
            if customers[i] == 'Y':
                suffixSum[i] += 1

     

        # sum of the two array
        minPenalty = float('inf')
        bestHours = 0

        for i in range(n+1):
            penalty = prefixSum[i] + suffixSum[i]
            if penalty < minPenalty:
                minPenalty = penalty
                bestHours = i

        return bestHours


        