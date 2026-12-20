class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        a={}
        for words in strs:
            keys="".join(sorted(words))
            if keys not in a:
                a[keys]=[]
            a[keys].append(words)
        return list(a.values()) 