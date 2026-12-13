class Solution:
    def kthFactor(self, n: int, k: int) -> int:
        factors = []

        for i in range(1, int(n ** 0.5) + 1):
            if n % i == 0:
                factors.append(i)

        for i in range(len(factors) - 1, -1, -1):
            other = n // factors[i]

            if other != factors[i]:
                factors.append(other)

        if k > len(factors):
            return -1

        return factors[k - 1]