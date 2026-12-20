class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        n = len(nums)
        k= len(set(nums))
        if n == k:
            return False
        else:
            return True

        