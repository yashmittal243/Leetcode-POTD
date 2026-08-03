from typing import List

class Solution:
    def stoneGameIII(self, stoneValue: List[int]) -> str:
        n = len(stoneValue)
        
        # dp[i] represents the max score difference a player can get starting at index i
        # We initialize with negative infinity to ensure the max() function works correctly
        dp = [float('-inf')] * (n + 1)
        
        # Base case: no stones left means a score difference of 0
        dp[n] = 0 
        
        # Evaluate the game from the last stone backwards to the first
        for i in range(n - 1, -1, -1):
            current_take_sum = 0
            
            # The player can take 1, 2, or 3 stones
            for k in range(1, 4):
                if i + k <= n:
                    current_take_sum += stoneValue[i + k - 1]
                    
                    # Maximize the score difference: (Stones taken) - (Opponent's optimal future difference)
                    dp[i] = max(dp[i], current_take_sum - dp[i + k])
                    
        # Alice goes first, so dp[0] represents her optimal score difference against Bob
        if dp[0] > 0:
            return "Alice"
        elif dp[0] < 0:
            return "Bob"
        else:
            return "Tie"