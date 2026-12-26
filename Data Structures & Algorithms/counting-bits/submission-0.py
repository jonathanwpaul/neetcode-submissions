class Solution:
    def countBits(self, n: int) -> List[int]:
        output = []

        def getCounts(n: int):
            return bin(n).count('1')

        for i in range(0, n + 1):
            output.append(getCounts(i))

        return output