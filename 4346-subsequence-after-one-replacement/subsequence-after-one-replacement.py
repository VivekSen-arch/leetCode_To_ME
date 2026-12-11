class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)

        if n > m:
            return False

        # Match prefix of s in t
        left = [-1] * (n + 1)
        j = 0

        for i in range(m):
            if j < n and s[j] == t[i]:
                j += 1
                left[j] = i

        # Already a subsequence
        if j == n:
            return True

        # Match suffix of s in t
        right = [-1] * (n + 1)
        j = n - 1

        for i in range(m - 1, -1, -1):
            if j >= 0 and s[j] == t[i]:
                right[j] = i
                j -= 1

        # Check if one character can be replaced
        for k in range(n):
            if k > 0 and left[k] == -1:
                continue

            if k < n - 1 and right[k + 1] == -1:
                continue

            l = -1 if k == 0 else left[k]
            r = m if k == n - 1 else right[k + 1]

            # At least one character of t must remain
            # available for the replacement.
            if r - l > 1:
                return True

        return False