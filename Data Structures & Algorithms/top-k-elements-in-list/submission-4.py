class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        s={}
        for i in nums:
            if i in s:
                s[i]+=1
            else:
                s[i] =1
        return sorted(s,key=s.get,reverse=True)[:k]

       
       
        