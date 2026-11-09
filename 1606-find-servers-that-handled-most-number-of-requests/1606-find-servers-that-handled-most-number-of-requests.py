
import heapq
from sortedcontainers import SortedList

class Solution:
    def busiestServers(self, k, arrival, load):
        free = SortedList(range(k))
        busy = []
        count = [0] * k

        for i, (a, l) in enumerate(zip(arrival, load)):
            while busy and busy[0][0] <= a:
                _, s = heapq.heappop(busy)
                free.add(s)

            if not free:
                continue

            j = free.bisect_left(i % k)
            s = free[j] if j < len(free) else free[0]

            free.remove(s)
            count[s] += 1
            heapq.heappush(busy, (a + l, s))

        m = max(count)
        return [i for i in range(k) if count[i] == m]
