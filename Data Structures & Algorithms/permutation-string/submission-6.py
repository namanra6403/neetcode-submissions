from collections import Counter
class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        l = 0 
        string1 = Counter(s1)

        for r in range(len(s2)):
            if s2[r] in string1:
                copy_string1 = string1.copy()
                l = r
                for i in range(l, len(s2)):
                    if s2[i] in copy_string1:
                        copy_string1[s2[i]] -= 1
                        if copy_string1[s2[i]] == 0:
                            del copy_string1[s2[i]]
                        if len(copy_string1) == 0:
                            return True 
                    else:
                        break 
        return False