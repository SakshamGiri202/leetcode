class Solution:
    def getAverages(self, nums: list[int], k: int) -> list[int]:

        # bruteforce method and tle occured
        # n = len(nums)

        # avg = 0
        # ans = [-1] * n
        # window_size = 2*k+1

        # for i in range(n):
        #     if i-k >= 0 and i+k <n:
        #         total = 0
        #         for j in range(i-k, i+k+1):
        #             total += nums[j]
        #         ans[i] = total // window_size

        # return ans

        # 2nd optimal approach 

        # n = len(nums)
        # avg = 0
        # ans = [-1] * n

        # window_sum = 0
        # window_size = (2*k)+1

        # if n < window_size:
        #     return ans

        # for i in range(window_size):
        #     window_sum += nums[i]
        # avg = window_sum // window_size

        # ans[k] = avg

        # for i in range(window_size, n):
        #     window_sum += nums[i] - nums[i-window_size]
        #     ans[i-k] = window_sum // window_size

        # return ans


        # 3nd window slidning approach 

        n = len(nums)
        w = 2*k+1
        res = [-1]*n

        if n < w:
            return res

        win_sum = sum(nums[:w])
        res[k] = win_sum // w

        for i in range(w, n):
            win_sum += nums[i] - nums[i-w]
            res[i-k] = win_sum // w
        

        return res
            