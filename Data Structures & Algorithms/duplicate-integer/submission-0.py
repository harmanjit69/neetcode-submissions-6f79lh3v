class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        dec = 0
        nums.sort()
        for i in range(len(nums)-1):
            if (nums[i] == nums[i+1]):
                dec = 1
                break
        if(dec ==1):
            return True
        else:
            return False
