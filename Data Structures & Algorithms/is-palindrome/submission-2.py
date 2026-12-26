class Solution:
    def isPalindrome(self, s: str) -> bool:
        def is_alnum(c: str):
            return c in 'abcdefghijklmnopqrstuvwxyz0123456789'
        
        cleaned = list(filter(is_alnum, s.lower()))
        print(cleaned)
        print([i for i, n in enumerate(cleaned) ])
        d = len(cleaned)
        if d % 2 == 0:
            return cleaned[:d//2] == cleaned[d:d//2 - 1:-1]
        else:
            return cleaned[:d//2] == cleaned[d:d//2:-1]
        
            
            




        