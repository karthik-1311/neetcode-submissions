class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        l={}
        for num in nums:
            l[num]=l.get(num,0)+1
        sort=sorted(l,key=l.get,reverse=True)
        return sort[:k]

         








         