class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        map = {} #val: i
        for i,n in enumerate(nums):
            if target - n in map:
                return[map[target-n],i]
            map[n]=i
