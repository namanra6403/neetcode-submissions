from collections import Counter
class Solution:
    def minWindow(self, s: str, t: str) -> str:
        l = 0 
        count = Counter(t)
        have, need = 0, len(count)

        acc = {}
        res = ""
        min_len = float("inf")

        for r in range(len(s)):
            acc[s[r]] = acc.get(s[r], 0) + 1
            if s[r] in count:
                if acc[s[r]] == count[s[r]]:
                    have += 1

            while have == need: 
                if min_len > (r - l + 1):
                    res = s[l:(r + 1)]
                    min_len = (r - l + 1)

                acc[s[l]] -= 1

                if s[l] in count and acc[s[l]] < count[s[l]]:
                    have -= 1

                l += 1

        return res