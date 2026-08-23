class Solution:
    def sumGame(self, num: str) -> bool:
        n = len(num)
        half = n // 2
        
        s1 = c1 = 0
        s2 = c2 = 0
        
        # Calculate sums and '?' counts for the left half
        for i in range(half):
            if num[i] == '?':
                c1 += 1
            else:
                s1 += int(num[i])
                
        # Calculate sums and '?' counts for the right half
        for i in range(half, n):
            if num[i] == '?':
                c2 += 1
            else:
                s2 += int(num[i])
                
        # If total '?' is odd, Alice gets the last move and trivially wins
        if (c1 + c2) % 2 != 0:
            return True
            
        # Bob wins if and only if the difference in current sums can be 
        # perfectly neutralized by his (9 - x) pairing strategy on the remaining '?'.
        if s1 - s2 == (c2 - c1) // 2 * 9:
            return False
            
        return True