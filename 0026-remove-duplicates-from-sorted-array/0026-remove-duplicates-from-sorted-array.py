class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        k=1
        i=0
        j=i+1
        while(j<len(nums)):
            if nums[i]!=nums[j]:
                nums[i+1]=nums[j]
                i+=1
                j+=1
                k+=1
            else:
                j+=1
        return k