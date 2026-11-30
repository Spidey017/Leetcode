class Solution:
    def decompressRLElist(self, nums: list[int]) -> list[int]:

        result=[]

        for i in range(0,len(nums)-1,2):

            while nums[i]!=0:
                result.append(nums[i+1])
                nums[i]=nums[i]-1

        return result

            


        