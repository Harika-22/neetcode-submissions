class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        map = {} #val : index

        for i, n in enumerate(nums): #i is index, n value
            diff = target - n
            if diff in map:
                return [map[diff], i]
            map[n] = i

        return
        