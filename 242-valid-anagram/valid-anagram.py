class Solution(object):
    def isAnagram(self, s, t):
        if len(s) != len(t):
            return False

        d = {}
        for i,j in zip(s,t):
            if i in d:
                d[i] += 1
            else:
                d[i] = 1
            if j in d:
                d[j] -= 1
            else:
                d[j] = -1
        for i in d:
            if d[i] != 0:
                return False
        return True
            
