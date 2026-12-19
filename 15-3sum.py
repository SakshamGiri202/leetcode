class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:

        n = len(nums)
        res = []
        
        nums.sort()

        for i in range(n-2):

            if i > 0 and nums[i] == nums[i-1]:
                continue

            left, right = i+1, n - 1

            while left < right:
                

                summ = nums[i] + nums[left] + nums[right]

                if summ == 0:
                    res.append([nums[i], nums[left], nums[right]])
                    left += 1
                    right -= 1
                    while left < right and nums[left] == nums[left-1]:
                        left +=1 

                elif summ > 0:
                    right -= 1
                elif summ < 0:
                    left += 1

        
        return res