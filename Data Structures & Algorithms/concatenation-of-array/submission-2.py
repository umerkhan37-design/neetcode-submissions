class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
    
     ## we are making first empty array name ans
     ans=[]
     for i in range(2):
        ## now we are not using append becaue it couunt index so it will do one extra 0 1 2 so
        for j in nums:
            ans.append(j)
     return ans








if __name__=="__main__":
     sol=Solution()
     arr=[1,3,4,1]
    
     print(sol.getConcatenation(arr))

        
