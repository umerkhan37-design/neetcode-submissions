class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        group={}
        for word in strs:
            key="".join(sorted(word))
            if key not in group:
                group[key]=[]

            group[key].append(word)

        return list(group.values())

            








if __name__=="__main__":
    sol=Solution()


    strs=["cat","sat","fast","water","shater","tac"]

    print(sol.groupAnagrams(strs))

        