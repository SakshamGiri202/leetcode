class Solution:
    def firstMissingPositive(self, nums: list[int]) -> int:

        # 1st bruteforce approach with 0(n) space complexity

        n = len(nums)

        flag = {i:False for i  in range(1,n+1)} 

        for i in range(n):
            if nums[i] in flag:
                flag[nums[i]] = True
        
        print(flag)

        for key, val in flag.items():
            if not val:
                return key 

        return (n+1)
        
        