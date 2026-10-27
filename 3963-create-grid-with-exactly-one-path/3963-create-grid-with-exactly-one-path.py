class Solution:
    def createGrid(self, m: int, n: int) -> list[str]:
        grid = []
        # The first row is entirely free cells to allow movement all the way to the right
        grid.append("." * n)
        
        # For all subsequent rows, block all columns except the last one (n-1)
        for _ in range(1, m):
            grid.append("#" * (n - 1) + ".")
            
        return grid