class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)

        # Mark existing bulb coverage
        for i, v in enumerate(lights):
            if v > 0:
                l = max(0, i - v)
                r = min(n - 1, i + v)

                diff[l] += 1
                diff[r + 1] -= 1

        ans = 0
        coverage = 0
        extra = -1

        for i in range(n):
            coverage += diff[i]

            if i <= extra:
                continue

            if coverage > 0:
                continue

            # Place additional bulb at i+1
            ans += 1
            extra = min(n - 1, i + 2)

        return ans