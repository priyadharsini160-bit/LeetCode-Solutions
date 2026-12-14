class Solution:
    def repeatedStringMatch(self, a: str, b: str) -> int:
        count = (len(b) + len(a) - 1) // len(a)

        if b in a * count:
            return count

        if b in a * (count + 1):
            return count + 1

        return -1