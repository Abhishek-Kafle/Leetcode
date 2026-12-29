class Solution(object):
    def topKFrequent(self, nums, k):
        count = {}
        for i in nums:
            if i in count:
                count[i] += 1
            else:
                count[i] = 1
        
        nums = list(dict(sorted(count.items(), key=lambda item: item[1], reverse=True)[:k]))
        
        return nums
        