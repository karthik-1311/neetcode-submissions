class Solution:

    def encode(self, strs: List[str]) -> str:
        s=[]
        for word in strs:
            k=len(word)
            word=str(k)+'#'+word
            s.append(word)
        return "".join(s)



    def decode(self, s: str) -> List[str]:
        k=[]
        i=0
        while i <len(s):
            j=s.find("#",i)
            le=int(s[i:j])
            k.append(s[j+1:j+1+le])
            i=j+1+le
        return k



        
