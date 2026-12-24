class MinStack:

    def __init__(self):
        self.items = []

    def push(self, val: int) -> None:
        self.items.append(val)

    def pop(self) -> None:
        if self.items:
            self.items.pop()
        else:
            return False

    def top(self) -> int:
        if self.items:
            return self.items[-1]
        else:
            return False

    def getMin(self) -> int:
        return min(self.items)
        # minVal = self.items[0]
        # for i in range(1,len(self.items)):
        #     curr = self.items[i]
        #     minVal = min(minVal, curr)
        # return minVal

        
