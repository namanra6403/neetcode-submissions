from collections import Counter
class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        count = Counter(s1)

        for i in range(len(s2)):
            n = i
            hmap = {}
            while n < len(s2) and s2[n] in count:
                hmap[s2[n]] = hmap.get(s2[n], 0) + 1
                if hmap == count: 
                    return True 
                n += 1

        return False
