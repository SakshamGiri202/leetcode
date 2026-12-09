class Solution:
    def applyOperations(self, nums: list[int]) -> list[int]:

        n = len(nums)

        i = 0

        while i < (n-1):
            if nums[i] != nums[i+1]:
                i += 1
            elif nums[i] == nums[i+1]:
                nums[i] = (nums[i]*2)
                nums[i+1] = 0
                i += 1
            else:
                break
            
        
        print(nums)

        #shifting zeros to end
        i = 0
        for j in range(n):
            if nums[j] != 0:
                nums[i], nums[j] = nums[j], nums[i]
                i+=1
            elif nums[i] == nums[j]:
                continue
        
        return nums

       
            