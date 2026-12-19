class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts={} # n : c

        for n in nums:
            counts[n] = 1 + counts.get(n,0)

        frequency = [[] for i in range(len(nums)+ 1)]

        #bucket sort
        for n,c in counts.items():
            #the count is the index
            frequency[c].append(n)
        
        res = []
        for i in range(len(frequency)-1, 0, -1):
            for n in frequency[i]:
                res.append(n)
                k -= 1
                if k == 0:
                    return res




        




         
