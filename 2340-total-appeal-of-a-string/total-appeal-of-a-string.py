class Solution:
    def appealSum(self, s: str) -> int:
        n = len(s)
        last = [-1] * 26
        total = 0
        for i, ch in enumerate(s):
            idx = ord(ch) - ord('a')
            contribution = (i - last[idx]) * (n - i)
            total += contribution
            last[idx] = i
        return total