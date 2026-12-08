class Solution:
    def maxConsecutiveAnswers(self, answerKey: str, k: int) -> int:

        # n = len(answerKey)

        # ws = {}
        # left = 0
        # count = 0

        # for right in range(n):

        #     ws[answerKey[right]] = ws.get(answerKey[right], 0) + 1

        #     while (right - left + 1) - max(ws.values()) > k:
                
        #         ws[answerKey[left]] -= 1
                
        #         left += 1

        #     count = max(count, right-left+1)
        
        # return count


        # 2nd approach by sliding window

        n = len(answerKey)

        tCount, fCount = 0, 0
        
        left, count = 0, 0

        for right in range(n):
            if answerKey[right] == 'F':
                fCount += 1
            else:
                tCount += 1

            while min(tCount, fCount) > k:

                if answerKey[left] == 'F':
                    fCount -= 1
                else:
                    tCount -= 1

                left += 1

            count = max(count, right - left + 1)

        return count