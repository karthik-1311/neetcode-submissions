class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums)==0:
            return 0
        nums.sort()
        current = [nums[0]]
        best=[]
        long=0
        for i in range(len(nums)-1):
            diff=nums[i+1]-nums[i]
            if diff ==0:
                continue
            elif diff == 1:
                current.append(nums[i+1])
            else:
                if len(current)>len(best):
                    best=current.copy()
                current=[nums[i+1]]



        if len(current)>len(best):
            best=current.copy()
        return len(best)
            
        