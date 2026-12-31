class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        reg={}
        half =len(nums)/2
        for i in range(len(nums)):
            if nums[i] not in reg:
                reg[nums[i]]=1
            elif nums[i] in reg:
                reg[nums[i]] += 1
            if reg[nums[i]]>half:
                return nums[i]

            





if __name__ =="__main__":

    sol=Solution()
    arr=[5,5,5,5,3,5,2,7,9]
    print(sol.majorityElement(arr))
        