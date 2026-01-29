class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        temp_dict = {}
        for i, num in enumerate(nums):
            if target - num in temp_dict:
                return [temp_dict[(target - num)], i]
            temp_dict[num] = i
