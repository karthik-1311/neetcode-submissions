class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        freq={}
        for w in strs:
            key="".join(sorted(w))
            if key not in freq:
                freq[key]=[]
            freq[key].append(w)
        return list(freq.values())