from collections import Counter
class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        target = Counter(s1)
        window = {}


        l = 0 

        for r in range(len(s2)):
            if s2[r] in window:
                window[s2[r]] += 1
            else:
                window[s2[r]] = 1

            if (r - l + 1) > len(s1):
                window[s2[l]] -= 1
                if window[s2[l]] == 0:
                    del window[s2[l]]
                l += 1

            if window == target:
                return True 

            
            

        return False


