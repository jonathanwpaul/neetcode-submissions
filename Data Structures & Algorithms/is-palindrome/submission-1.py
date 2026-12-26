class Solution:
    def isPalindrome(self, s: str) -> bool:
        pA = 0 
        pB = len(s) - 1

        while pA < pB:
            if not s[pA].isalnum():
                pA += 1
            elif not s[pB].isalnum():
                pB -= 1
            else:
                if s[pA].lower() != s[pB].lower():
                    return False
                
                pA += 1
                pB -= 1
        
        return True
            
            
            




        