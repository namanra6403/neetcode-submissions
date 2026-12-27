class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) == 0:
            return 0
        if s == " ":
            return 1 
        curr = set()

        l = 0 
        curr.add(s[l])
        maxlen = 1

        for r in range(1, len(s)):
            while l < r and s[r] in curr:
                curr.remove(s[l])
                l += 1
            maxlen = max(maxlen, (r - l + 1))
            curr.add(s[r])

        return maxlen
