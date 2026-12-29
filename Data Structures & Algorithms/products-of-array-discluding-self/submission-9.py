class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        res = [1] * n

        prefix = 1

        # Calculate prefix products
        for i in range(n):
            res[i] = prefix
            prefix *= nums[i]

        postfix = 1

        # Calculate postfix products
        for i in range(n - 1, -1, -1):
            res[i] *= postfix
            postfix *= nums[i]

        return res