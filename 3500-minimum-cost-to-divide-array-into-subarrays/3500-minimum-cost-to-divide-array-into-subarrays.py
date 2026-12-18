
from typing import List
from collections import deque

class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)

        preNum = [0] * (n + 1)
        preCost = [0] * (n + 1)

        for i in range(n):
            preNum[i + 1] = preNum[i] + nums[i]
            preCost[i + 1] = preCost[i] + cost[i]

        INF = float('inf')
        prev = [INF] * (n + 1)
        prev[0] = 0

        ans = INF

        for g in range(1, n + 1):
            curr = [INF] * (n + 1)
            hull = deque()

            def add(m, b):
                while len(hull) >= 2:
                    m1, b1 = hull[-2]
                    m2, b2 = hull[-1]

                    if (b2 - b1) * (m2 - m) >= (b - b2) * (m1 - m2):
                        hull.pop()
                    else:
                        break

                hull.append((m, b))

            def query(x):
                while len(hull) >= 2:
                    m1, b1 = hull[0]
                    m2, b2 = hull[1]

                    if m2 * x + b2 <= m1 * x + b1:
                        hull.popleft()
                    else:
                        break

                m, b = hull[0]
                return m * x + b

            for i in range(g, n + 1):
                p = i - 1

                if prev[p] != INF:
                    add(-preCost[p], prev[p])

                x = preNum[i] + k * g

                curr[i] = x * preCost[i] + query(x)

            ans = min(ans, curr[n])
            prev = curr

        return ans
