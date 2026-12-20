class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        s={}
        for i in range(len(nums)):
            key=target-nums[i]
            if key in s:
                return [s[key],i]
            else:
                s[nums[i]]=i
    