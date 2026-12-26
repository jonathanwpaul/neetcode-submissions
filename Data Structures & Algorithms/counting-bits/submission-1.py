class Solution:
    def countBits(self, n: int) -> List[int]:
        outputs = [0]
        offset = 1

        for i in range(1, n + 1):
            if i == 2*offset:
                offset = i
            
            outputs.append(1 + outputs[i - offset])

        return outputs