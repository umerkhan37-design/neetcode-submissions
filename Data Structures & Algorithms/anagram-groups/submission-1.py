class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        group={}
        for words in strs:
            key="".join(sorted(words))
            if key not in group:
                group[key]=[]
            group[key].append(words)



        return list(group.values())







if __name__=="__main__":
    sol=Solution()


    strs=["cat","sat","fast","water","shater","tac"]

    print(sol.groupAnagrams(strs))

        