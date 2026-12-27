class Solution(object):
    def smallerNumbersThanCurrent(self, nums):
        tot_nums = []
        for i in range(len(nums)):
            tot_nums.append(0)
            temp = 0
            for j in range(len(nums)):
                if nums[i] > nums[j]:
                    temp += 1
                tot_nums[i] = temp
        return(tot_nums)
        