class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        res=[]
        n=len(nums)
        count={}
        for i in nums:
            count[i]=1+count.get(i,0)
        for key,value in count.items():
            if value>n//3:
                res.append(key)
        return res     