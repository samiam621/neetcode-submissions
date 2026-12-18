class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = {}
        highest=[]
        res=[]
        for n in nums:
            counts[n] = 1 + counts.get(n,0)

        sortedList = sorted(counts, key=counts.get, reverse=True)
        return sortedList[:k]
        


        




         
