class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        seen={}
        for i in strs:
            w="".join(sorted(i))
            if w not in seen:
                seen[w]=[]
            seen[w].append(i)
        return list(seen.values())
        