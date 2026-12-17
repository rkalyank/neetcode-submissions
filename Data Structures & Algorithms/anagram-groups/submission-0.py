class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        group = {}
        for sr in range(len(strs)):
            sorted_sr = "".join(sorted(strs[sr]))
            if sorted_sr not in group:
                group[sorted_sr] = []
            group[sorted_sr].append(strs[sr])

        return list(group.values())
        


            

        