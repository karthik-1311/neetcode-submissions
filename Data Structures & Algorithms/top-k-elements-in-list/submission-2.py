class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq={}
        for i in nums:
            key=i
            if key not in freq:
                freq[key]=1
            else:
                freq[key]+=1
        return sorted(freq,key=freq.get,reverse=True)[:k]
            
        