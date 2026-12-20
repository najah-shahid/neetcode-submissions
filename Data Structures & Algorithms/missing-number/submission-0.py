class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        n = len(nums)
        total = (n * (n + 1))//2
        actual = 0
        for num in nums:
            actual += num
        return total - actual
        