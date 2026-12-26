class Solution:
    delimiter = "#"
    def encode(self, strs: List[str]) -> str:
        out = ""
        for s in strs:
            out += str(len(s))
            out += self.delimiter
            out += s
        
        return out
        

    def decode(self, s: str) -> List[str]:
        i = 0
        out = []
        while len(s) > 0:
            split = s.split(self.delimiter, 1)
            length = int(split[0])
            s = split[1]
            substring = s[0:length]
            out.append(substring)
            s = s[length:]
        
        return out