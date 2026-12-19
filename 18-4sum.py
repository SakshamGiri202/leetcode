class Solution:
    def fourSum(self, nums: list[int], target: int) -> list[list[int]]:
        
        n = len(nums)
        res = []

        nums.sort()

        for i in range(n-3):
            for j in range(i+1, n-2):

                if i > 0 and nums[i] == nums[i-1]:
                    continue
                
                if j > i+1 and nums[j] == nums[j-1]:
                    continue

                left, right = j+1, n-1

                while left < right:

                    summ = nums[i] + nums[j] + nums[left] + nums[right]

                    if summ >  target:
                        right -= 1
                    elif summ < target:
                        left += 1
                    elif summ == target:
                        res.append([nums[i], nums[j], nums[left], nums[right]])
                        left +=1
                        right -=1
                        while left < right and nums[left] == nums[left-1]:
                            left +=1

        return res

