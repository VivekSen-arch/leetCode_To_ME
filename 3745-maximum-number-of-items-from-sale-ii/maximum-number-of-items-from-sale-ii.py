from typing import List

class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        items.sort(key=lambda x: x[1])

        n = len(items)
        max_factor = max(factor for factor, price in items)

        freq = [0] * (max_factor + 1)

        for factor, price in items:
            freq[factor] += 1

        for i in range(1, max_factor + 1):
            for j in range(i * 2, max_factor + 1, i):
                freq[i] += freq[j]

        min_price = items[0][1]
        ans = 0

        for factor, price in items:
            if price > 2 * min_price:
                break

            free_count = freq[factor] - 1

            take = min(free_count, budget // price)

            ans += take * 2
            budget -= take * price

        ans += budget // min_price

        return ans
