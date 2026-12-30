class Solution(object):
    def kthDistinct(self, arr, k):
        d = {}
        for i in arr:
            if i in d:
                d[i] += 1
            else:
                d[i] = 1
        for x in arr:
            if d[x] == 1:
                k -= 1
                if k == 0:
                    return x
        return""
            