from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hmap = defaultdict(list)

        for s in strs:
            word = [0] * 26
            for c in s:
                character = (ord(c) - ord('a'))
                word[character] += 1

            hmap[tuple(word)].append(s)

        return list(hmap.values())