from collections import Counter
class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(t) > len(s):
            return ""
        
        l = 0 
        min_len = float('inf')
        res = ""
        curr = {}

        count_t = Counter(t)
        have, need = 0, len(count_t)

        for r in range(len(s)):
            curr[s[r]] = curr.get(s[r], 0) + 1

            if s[r] in count_t and  curr[s[r]] == count_t[s[r]]:
                have += 1

            while have == need:
                if (r - l + 1) < min_len:
                    res = s[l:(r+1)]
                    min_len = r - l + 1

                curr[s[l]] -= 1

                if s[l] in count_t and curr[s[l]] < count_t[s[l]]:
                    have -= 1
                
                l += 1

        return res

