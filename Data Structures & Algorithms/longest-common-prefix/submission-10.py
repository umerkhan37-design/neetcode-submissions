class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        ans=""
        ## ans for returning answer to count  c and a  AND OTHER ALUES  so 
        ## these are out steps 1) first word  to take cat then check others we 
        ## then we have to campare thr words of first letter matches other 1st 2nd or so one '
        ## if lets say first word is longest string cond apply dont move forward
        ## if word is not camparable dont add anything letter in ans just return ans
        first_word=strs[0]
        for i in range(len(first_word)):
            letter=first_word[i]
            for word in strs:
                if i==len(word)    or letter!=word[i]:
                    return ans
            ans+=letter

        return ans
    

             

        




if __name__ == "__main__":
    Sol=Solution()


    strs=["cat","car","caugh"]
    print(Sol.longestCommonPrefix(strs))