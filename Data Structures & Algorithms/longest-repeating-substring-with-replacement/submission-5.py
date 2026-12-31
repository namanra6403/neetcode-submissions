class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        track = {}
        res = 1

        l = 0 

        for r in range(len(s)):
            track[s[r]] = track.get(s[r], 0) + 1
            
            while (r - l + 1) - max(track.values()) > k:
                track[s[l]] -= 1
                if track[s[l]] == 0:
                    del track[s[l]]
                
                l += 1

            res = max(res, (r - l + 1))

        return res