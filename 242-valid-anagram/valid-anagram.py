class Solution(object):
    def isAnagram(self, s, t):
        
        if len(s) != len(t):
            print(False)

        d = {}
        for i in s:
            if i in d:
                d[i] += 1
            else:
                d[i] = 1

        for i in t:
            if i in d:
                d[i] -= 1
            elif i not in d:
                return False
        for i in d:
            if d[i] != 0:
                return False
        return True
            
