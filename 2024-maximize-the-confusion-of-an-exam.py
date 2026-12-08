class Solution:
    def maxConsecutiveAnswers(self, answerKey: str, k: int) -> int:

        n = len(answerKey)

        ws = {}
        left = 0
        count = 0

        for right in range(n):

            ws[answerKey[right]] = ws.get(answerKey[right], 0) + 1

            while (right - left + 1) - max(ws.values()) > k:
                
                ws[answerKey[left]] -= 1
                
                left += 1

            count = max(count, right-left+1)
        
        return count

            