class Solution:
    def beautifulArray(self, n: int) -> list[int]:
        if n == 1:
            return [1]

        odd = self.beautifulArray((n + 1) // 2)
        even = self.beautifulArray(n // 2)

        ans = []

        for x in odd:
            ans.append(2 * x - 1)

        for x in even:
            ans.append(2 * x)

        return ans