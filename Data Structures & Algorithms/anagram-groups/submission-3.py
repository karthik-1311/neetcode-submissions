class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        seen = {}
        for i in strs:
            a = "".join(sorted(i))
            if a not in seen:
                seen[a]=[]
            seen[a].append(i)
        return list(seen.values())


      