class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        chrs = defaultdict(list)
        res=[]
        
        for word in strs:
            sorted_word = "".join(sorted(word))
            chrs[sorted_word].append(word)

        for vals in chrs.values():
            res.append(vals)
        return res

        