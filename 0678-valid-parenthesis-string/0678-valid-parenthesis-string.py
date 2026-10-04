class Solution:
    def checkValidString(self, s: str) -> bool:
        low = 0   # Minimum possible open parentheses count
        high = 0  # Maximum possible open parentheses count
        
        for char in s:
            if char == '(':
                low += 1
                high += 1
            elif char == ')':
                low = max(0, low - 1)
                high -= 1
            else:  # char == '*'
                low = max(0, low - 1)  # Treated as ')'
                high += 1              # Treated as '('
            
            if high < 0:
                return False
                
        return low == 0