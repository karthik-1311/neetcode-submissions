class Solution:
    def isPalindrome(self, s: str) -> bool:
        result = "".join(c for c in s.lower() if c.isalnum())
        left=0
        right=len(result)-1
        while left<right:
            if result[left]!=result[right]:
                return False
            right-=1
            left+=1
        return True
            

       



        
        