class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
    
     ## we are making first empty array name ans
     ans=[]
     for i in nums:
         ans.append(i)
     for j in nums:
         ans.append(j)
     return ans      








if __name__=="__main__":
     sol=Solution()
     arr=[1,3,4,1]
    
     print(sol.getConcatenation(arr))

        
