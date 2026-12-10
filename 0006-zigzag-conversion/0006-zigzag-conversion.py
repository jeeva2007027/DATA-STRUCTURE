class Solution(object):
    def convert(self, s, numRows):
        if numRows==1 or numRows>=len(s):
            return s
        rows=[""]*numRows
        curr,direc=0,1
        for ch in s:
            rows[curr]+=ch
            if curr==0:
                direc=1
            elif curr==numRows-1:
                direc=-1
            curr+=direc
        return ''.join(rows)    