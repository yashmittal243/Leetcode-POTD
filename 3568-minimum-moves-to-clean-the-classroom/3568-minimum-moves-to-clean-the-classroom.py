from collections import deque

class Solution:
    def minMoves(self, classroom: list[str], energy: int) -> int:
        n, m = len(classroom), len(classroom[0])
        
        start = None
        litter_map = {}
        
        for r in range(n):
            for c in range(m):
                if classroom[r][c] == 'S':
                    start = (r, c)
                elif classroom[r][c] == 'L':
                    litter_map[(r, c)] = len(litter_map)
                    
        total_litter = len(litter_map)
        target_mask = (1 << total_litter) - 1
        
        # If there is no litter to collect
        if target_mask == 0:
            return 0
            
        sr, sc = start
        
        # best_energy[r][c][mask] stores max energy seen so far at state (r, c, mask)
        best_energy = [[[-1] * (1 << total_litter) for _ in range(m)] for _ in range(n)]
        
        queue = deque([(sr, sc, 0, energy, 0)]) # (r, c, mask, current_energy, moves)
        best_energy[sr][sc][0] = energy
        
        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        
        while queue:
            r, c, mask, curr_e, moves = queue.popleft()
            
            if curr_e <= 0:
                continue
                
            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                
                if 0 <= nr < n and 0 <= nc < m and classroom[nr][nc] != 'X':
                    cell = classroom[nr][nc]
                    next_mask = mask
                    
                    if cell == 'L':
                        next_mask |= (1 << litter_map[(nr, nc)])
                        
                    # Check if all litter is collected
                    if next_mask == target_mask:
                        return moves + 1
                    
                    # Compute next energy
                    if cell == 'R':
                        next_e = energy
                    else:
                        next_e = curr_e - 1
                    
                    # Only proceed if we have valid energy and improved energy state
                    if next_e > 0 and next_e > best_energy[nr][nc][next_mask]:
                        best_energy[nr][nc][next_mask] = next_e
                        queue.append((nr, nc, next_mask, next_e, moves + 1))
                        
        return -1