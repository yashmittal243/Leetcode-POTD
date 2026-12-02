from collections import Counter
from math import isqrt


class Solution:
    def largestComponentSize(self, nums: list[int]) -> int:
        max_val = max(nums)
        parent = list(range(max_val + 1))
        size = [1] * (max_val + 1)

        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        def union(a: int, b: int) -> None:
            ra, rb = find(a), find(b)
            if ra == rb:
                return
            if size[ra] < size[rb]:
                ra, rb = rb, ra
            parent[rb] = ra
            size[ra] += size[rb]

        for num in nums:
            for f in range(2, isqrt(num) + 1):
                if num % f == 0:
                    union(num, f)
                    union(num, num // f)

        counts = Counter(find(num) for num in nums)
        return max(counts.values())