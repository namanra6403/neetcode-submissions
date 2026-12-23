from collections import Counter, defaultdict
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = Counter(nums)
        num = defaultdict(list)

        for number, freq in count.items():
            num[freq].append(number)
        
        res = []
        for n in range(len(nums), 0, -1):
            if n in num:
                for f in num[n]:
                    res.append(f)
                    if len(res) == k:
                        break
            if len(res) == k:
                break

        return res