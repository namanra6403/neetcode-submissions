class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        curr = set()
        l = 0
        maxlen = 0

        for r in range(len(s)):
            while s[r] in curr:
                curr.remove(s[l])
                l += 1

            curr.add(s[r])
            maxlen = max(maxlen, r - l + 1)

        return maxlen