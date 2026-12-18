class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = {}
        highest=[]
        res=[]
        for num in nums:
            if num not in counts:
                counts[num] = 0
            counts[num] += 1

        sortedList = sorted(counts, key=counts.get, reverse=True)
        return sortedList[:k]
        


        




         
