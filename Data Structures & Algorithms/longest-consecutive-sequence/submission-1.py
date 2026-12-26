class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums_set = set(nums)
        res = 0
        for num in nums_set:
            if (num - 1) in nums_set:
                continue
            seq_num = num
            size = 0
            while seq_num in nums_set:
                size += 1
                seq_num += 1
            if size > res:
                res = size
        return res