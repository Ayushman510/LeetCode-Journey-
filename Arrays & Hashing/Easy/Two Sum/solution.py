class Solution(object):
    def twoSum(self, nums, target):
        dict={}
        for i in range(len(nums)):
            need = target-nums[i]

            if need in dict.keys():
                return i,dict[need]
            dict[nums[i]]=i
        