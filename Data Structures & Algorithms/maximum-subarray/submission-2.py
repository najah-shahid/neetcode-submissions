class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        n = len(nums)
        prevMaxSubArraySum = nums[0]
        res = nums[0]
        for i in range(1, n):
            prevMaxSubArraySum = max(nums[i],nums[i]+prevMaxSubArraySum)
            res = max(prevMaxSubArraySum, res)
        return res
        # def maxFinder(running_sum, i):
        #     if i >= n:
        #         return running_sum
        #     m1 = maxFinder(running_sum + nums[i], i+1)
        #     m2 = maxFinder(nums[i], i+1)
        #     if i == 0:
        #         return max(m1, m2)
        #     return max(m1, m2, running_sum)
    
        # return maxFinder(0, 0)


            
            


        