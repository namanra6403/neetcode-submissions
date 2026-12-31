import math 
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        max_speed = 0
        for i in range(len(piles)):
            max_speed = max(max_speed, piles[i])

        l, r = 1, max_speed

        while l < r: 
            mid = (l + r) // 2
            hours = 0
            for i in range(len(piles)):
                hours += math.ceil(piles[i]/mid)

            if hours <= h:
                r = mid 
            else:
                l = mid + 1

        return l