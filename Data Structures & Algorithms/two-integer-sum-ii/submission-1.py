class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        seen={}
        for i in range(len(numbers)):
            key=target-numbers[i]
            if key in seen:
                return [seen[key]+1,i+1]
            seen[numbers[i]]=i
