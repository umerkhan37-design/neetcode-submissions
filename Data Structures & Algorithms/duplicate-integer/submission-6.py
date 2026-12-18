class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
       seen=set()
       for n in nums:
            if n in seen:
                return True
            seen.add(n)
       return False 



if __name__=="__main__":

    Sol=Solution()
    arr=[1,2,3,4]

    print(Sol.hasDuplicate(arr))
