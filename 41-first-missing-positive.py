class Solution:
    def firstMissingPositive(self, nums: list[int]) -> int:

        # 1st bruteforce approach with 0(n) space complexity

        # n = len(nums)

        # flag = {i:False for i  in range(1,n+1)} 

        # for i in range(n):
        #     if nums[i] in flag:
        #         flag[nums[i]] = True
        
        # print(flag)

        # for key, val in flag.items():
        #     if not val:
        #         return key 

        # return (n+1)
        
        # 2nd optimal approach with 0(1) space complexity

        # n = len(nums)

        # contains1 = False

        # for i in range(n):
        #     if nums[i] == 1:
        #         contains1 = True
            
        #     if nums[i] <= 0 or nums[i] > n:
        #         nums[i] = 1
            

        # if contains1 == False:
        #     return 1

        # for i in range(n):
        #     num = abs(nums[i])
        #     idx = num - 1

        #     if nums[idx] < 0:
        #         continue

        #     nums[idx] *= -1

        # for i in range(n):
        #     if nums[i] > 0:
        #         return (i+1)

        # return (n+1) 

        # 3rd approach set hashmap with 0(n) space

        n = len(nums)
        seen = set(nums)

        for i in range(1, n+2):
            if i in seen:
                continue
            else:
                return i
