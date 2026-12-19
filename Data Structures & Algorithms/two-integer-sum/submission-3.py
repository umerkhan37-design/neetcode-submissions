class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        register={}
        for i in range(len(nums)):
            need=target-nums[i]
            if need in register:
                return [register[need],i]
            else:
                register[nums[i]]=i    



if __name__=="__main__":
    sol=Solution()
    array=[3,4,5,6]
    target=7
    print(sol.twoSum(array,target))

        