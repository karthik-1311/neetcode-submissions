class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        k=[]
        n=len(nums)
        for i in range(0,n-1):
            for j in range(i+1,n):
                if nums[i]+nums[j]== target:
                    k.append(i)
                    k.append(j)
        return k

        