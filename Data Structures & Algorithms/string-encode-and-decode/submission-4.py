class Solution:

    def encode(self, strs: List[str]) -> str:
        if len(strs) == 0:
            return ''

        encoded = ','.join([str(len(s)) for s in strs]) + '#' + ''.join(strs)
        return encoded

    def decode(self, s: str) -> List[str]:
        if len(s) == 0:
            return []
        
        length_section = s.split('#')[0]
        content = '#'.join(s.split('#')[1:])
        lengths = length_section.split(',')

        out = []
        cursor = 0
        for l_str in lengths:
            l = int(l_str)
            current_string = content[cursor:cursor + l]
            out += [current_string]
            cursor += l

        return out







