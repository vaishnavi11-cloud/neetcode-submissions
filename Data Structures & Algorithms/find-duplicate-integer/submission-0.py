class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        count={}
        for i in nums:
            count[i]=1+count.get(i,0)
        for index,value in count.items():
            if count[index]!=1:
                return index
        return -1