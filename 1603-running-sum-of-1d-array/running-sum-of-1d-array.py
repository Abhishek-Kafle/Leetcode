class Solution(object):
    def runningSum(self, nums):
        for i in range(len(nums)):
            while i-1>=0:
                nums[i] = nums[i] + nums[i-1]
                break
        return nums
        