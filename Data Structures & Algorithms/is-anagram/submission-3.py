class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(t)!=len(s):
            return False

        CountS={}  
        CountT={}
        for letter in s:
            if letter in CountS:
                CountS[letter]+=1
            else:
                CountS[letter]=1
        for letter in t:
            if letter in CountT:
                CountT[letter]+=1
            else:
                CountT[letter]=1

        return CountS==CountT       
              
              
              


      
if __name__=="__main__":

    sol=Solution()
    t='car'
    s='rac'
    print(sol.isAnagram(t,s))

        