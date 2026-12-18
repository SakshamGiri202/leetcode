class Solution:
    def numRescueBoats(self, people: list[int], limit: int) -> int:
        
        n = len(people)
        left = 0
        right = n - 1
        count = 0

        people.sort()

        while left <= right:
            s = people[left] + people[right]
            if s <= limit:
                left +=1
                right -=1
            else:
                right -=1
            count +=1
            
        return count