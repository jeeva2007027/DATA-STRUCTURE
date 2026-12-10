class Solution(object):
    def intersection(self, nums1, nums2):
        s1,s2=set(nums1),set(nums2)
        r=[i for i in s1 if i in s2]
        return r
        