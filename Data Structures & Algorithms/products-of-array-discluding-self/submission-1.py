class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        n = len(nums)
        output = [1] * n

        prefix = 1

        # Calculate prefix products
        for i in range(n):
            output[i] = prefix
            prefix *= nums[i]

        suffix = 1

        # Calculate suffix products
        for i in range(n - 1, -1, -1):
            output[i] *= suffix
            suffix *= nums[i]

        return output