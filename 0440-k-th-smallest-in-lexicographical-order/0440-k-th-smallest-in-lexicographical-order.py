class Solution:
    def findKthNumber(self, n: int, k: int) -> int:
        def count_steps(prefix: int, limit: int) -> int:
            steps = 0
            first = prefix
            last = prefix
            while first <= limit:
                steps += min(limit + 1, last + 1) - first
                first *= 10
                last = last * 10 + 9
            return steps

        curr = 1
        k -= 1  # We start at the 1st element (1)

        while k > 0:
            steps = count_steps(curr, n)
            if steps <= k:
                # Skip entire subtree rooted at `curr`
                curr += 1
                k -= steps
            else:
                # Descend into `curr`'s subtree
                curr *= 10
                k -= 1

        return curr