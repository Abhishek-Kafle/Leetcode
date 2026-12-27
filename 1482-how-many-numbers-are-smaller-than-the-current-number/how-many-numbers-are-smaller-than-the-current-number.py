class Solution(object):
    def smallerNumbersThanCurrent(self, nums):
        tot_nums = []
        for i in range(len(nums)):
            tot_nums.append(0)
            for j in range(len(nums)):
                if nums[i] > nums[j]:
                    tot_nums[i] += 1
        return(tot_nums)
        