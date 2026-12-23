class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = [1] * len(nums)
        prefix = 1

        for i in range(len(res)):
            res[i] = prefix 
            prefix = res[i] * nums[i]

        # [1, 1, 2, 8]

        postfix = 1

        for i in range((len(res) - 1), -1, -1):
            res[i] *= postfix 
            postfix = postfix * nums[i]

        return res

        # [48, 24,12,8]