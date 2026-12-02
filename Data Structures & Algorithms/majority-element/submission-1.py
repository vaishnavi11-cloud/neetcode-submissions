class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        n=len(nums)
        N=n//2
        count={}
        for num in nums:
            count[num]=1+count.get(num,0)
        for key,value in count.items():
            if value>=N:
                return key
        
