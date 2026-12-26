class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        pairs = {'{':'}', '[':']', '(':')'}

        for c in s:
            if c in '{[(':
                stack.append(c)
            elif len(stack) == 0:
                return False
            else:
                p = stack.pop()
                if c != pairs[p]:
                    return False
            
        return len(stack) == 0
            