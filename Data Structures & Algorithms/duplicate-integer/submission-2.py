class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
         return len(nums) != len(set(nums))
#compare the length of nums versus the length of nums if 
#there were no duplicates 