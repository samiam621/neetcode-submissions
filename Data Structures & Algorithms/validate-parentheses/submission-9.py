class Solution:
    def isValid(self, s: str) -> bool:
        closeToOpen = {")":"(", "]": "[", "}": "{"}
        stack = []
        #if you see the closing of the top of the stack you pop it
        #s="([{}])"
        # ([{  }
        # if you start with a closing bracket without anything in the stack then you return False because its invalid
        for b in s:
            if b in closeToOpen and stack:
                if stack[-1] == closeToOpen[b]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(b)
        return True if not stack else False 