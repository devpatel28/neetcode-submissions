class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        num2 = []
        for i in range(len(nums)):
            if nums[i] != 0:
                num2.append(nums[i])
            nums[i] = 0
        for j in range(len(num2)):
            nums[j] = num2[j]