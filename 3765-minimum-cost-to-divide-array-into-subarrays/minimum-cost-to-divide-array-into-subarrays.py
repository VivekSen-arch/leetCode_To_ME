from typing import List
from collections import deque

class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)

        P = [0] * (n + 1)
        C = [0] * (n + 1)

        for i in range(n):
            P[i + 1] = P[i] + nums[i]
            C[i + 1] = C[i] + cost[i]

        INF = float('inf')

        prev = [INF] * (n + 1)
        prev[0] = 0

        ans = INF

        for t in range(1, n + 1):

            hull = deque()
            curr = [INF] * (n + 1)

            def add_line(m, b):
                while len(hull) >= 2:
                    m1, b1 = hull[-2]
                    m2, b2 = hull[-1]

                    if ((b2 - b1) * (m2 - m) >=
                            (b - b2) * (m1 - m2)):
                        hull.pop()
                    else:
                        break

                hull.append((m, b))

            if prev[t - 1] != INF:
                add_line(-C[t - 1], prev[t - 1])

            for i in range(t, n + 1):

                x = P[i] + k * t

                while (len(hull) >= 2 and
                       hull[1][0] * x + hull[1][1] <=
                       hull[0][0] * x + hull[0][1]):
                    hull.popleft()

                if hull:
                    m, b = hull[0]
                    curr[i] = x * C[i] + m * x + b

                if i < n and prev[i] != INF:
                    add_line(-C[i], prev[i])

            ans = min(ans, curr[n])
            prev = curr

        return ans
