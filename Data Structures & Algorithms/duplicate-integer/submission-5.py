class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        seen=set()
        for num in nums:
             if num in seen:
                return True
             seen.add(num)
        return False
    
        


if __name__=="__main__":

    Sol=Solution()
    arr=[1,2,3,4]

    print(Sol.hasDuplicate(arr))
