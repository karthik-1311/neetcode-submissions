class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dist={}
        for i in nums:
            key=i
            if key not in dist:
                dist[key]=1
            else:
                dist[key]+=1
        return sorted(dist,key=dist.get,reverse=True)[:k]
       
        