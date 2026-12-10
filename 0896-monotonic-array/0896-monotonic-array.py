class Solution(object):
    def isMonotonic(self, nums):
        l=nums
        return True if sorted(l)==nums or sorted(l,reverse=True)==nums else False
        