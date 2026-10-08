class Solution:
    def removeOuterParentheses(self, s: str) -> str:
        result = []
        opened = 0
        
        for char in s:
            if char == '(':
                # Only append '(' if it is not the outermost parenthesis of a primitive group
                if opened > 0:
                    result.append(char)
                opened += 1
            else:
                opened -= 1
                # Only append ')' if it is not closing the outermost parenthesis
                if opened > 0:
                    result.append(char)
                    
        return "".join(result)