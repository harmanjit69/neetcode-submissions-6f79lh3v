class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        mul = 1
        output = []
        j = 0
        while( j < len(nums)):
            for i in range(len(nums)):
                if( i != j ):
                    mul *= nums[i]
            output.append(mul)
            mul = 1
            j += 1
        return output