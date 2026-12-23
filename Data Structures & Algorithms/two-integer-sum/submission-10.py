class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        m={}
        for i in range(len(nums)):
            a=target-nums[i]
            if a in m:
                return [m[a],i]
            else:
                m[nums[i]]=i
            

        