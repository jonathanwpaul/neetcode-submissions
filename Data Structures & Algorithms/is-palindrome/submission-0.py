class Solution:
    def isPalindrome(self, s: str) -> bool:
        validstring = [c.lower() for c in s if c.isalnum()] # "abcdefghijklmnopqrstuvwxyz0123456789"
        stack = []

        i = 0 
        while i < len(validstring) // 2:
            stack.append(validstring[i])
            i += 1

        if len(validstring) % 2 == 1:
            i += 1

        while i < len(validstring):
            lastChar = stack.pop()
            if lastChar != validstring[i]:
                return False
                
            i += 1
     
        return True




        