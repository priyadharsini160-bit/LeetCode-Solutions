class Solution:
    def calculateScore(self, word: str, chars: str, limits: List[int]) -> int:
        freq = dict(zip(chars, limits))
        score = 0

        for ch in word:
            if ch in freq and freq[ch] > 0:
                score += 1
                freq[ch] -= 1

        return score