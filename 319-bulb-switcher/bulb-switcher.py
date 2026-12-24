class Solution(object):
    def bulbSwitch(self, n):
        total = 0
        i=1
        while i*i <= n:
            total+=1
            i+=1
        return total
            