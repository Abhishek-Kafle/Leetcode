class Solution(object):
    def smallerNumbersThanCurrent(self, nums):
        d = {}
        for i in sorted(nums):
            if i in d:
                d[i] += 1
            else:
                d[i] = 1
        
        for j in range(len(nums)):
            temp = 0
            for i in d:
                if nums[j] > i:
                    temp += d[i]
            nums[j] = temp

        return(nums)
                     
            
        