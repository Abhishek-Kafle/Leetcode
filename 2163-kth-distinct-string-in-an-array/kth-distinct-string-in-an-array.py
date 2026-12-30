class Solution(object):
    def kthDistinct(self, arr, k):
        while k>0:
            for i in range(len(arr)):
                temp = arr.pop(i)
                if temp not in arr:
                    if k == 1:
                        return(temp)
                    k-=1
                arr.insert(i,temp)
            break
        return ""