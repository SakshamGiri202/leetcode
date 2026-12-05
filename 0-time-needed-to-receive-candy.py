class Solution:
    def candyDistribution(self, numAdults: int, numChildren: int) -> int:
        time = 0
        children_ahead = numChildren
        adults = numAdults

        while True:
            child_candies = 8
            adult_candies = 4

            if adults < adult_candies:
                child_candies += (adult_candies -adults)
                adults = 0
            else:
                adults -= adult_candies

            if child_candies >= children_ahead + 1:
                return time

            children_ahead -= child_candies
            time += 5
        