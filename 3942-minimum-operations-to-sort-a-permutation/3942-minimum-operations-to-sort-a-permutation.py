from collections import deque
from typing import List

class Solution:
    def minOperations(self, nums: List[int]) -> int:
        n = len(nums)
        pos = [0] * n
        for i, val in enumerate(nums):
            pos[val] = i
            
        # Check Candidate 0 (has_reversed = 0: rotations of nums)
        valid0 = True
        diff0 = (pos[0] - 0) % n
        for i in range(n):
            if (pos[i] - i) % n != diff0:
                valid0 = False
                break
        cand0_shift = diff0 if valid0 else None
            
        # Check Candidate 1 (has_reversed = 1: rotations of reversed nums)
        valid1 = True
        diff1 = (n - 1 - pos[0] - 0) % n
        for i in range(n):
            if (n - 1 - pos[i] - i) % n != diff1:
                valid1 = False
                break
        cand1_shift = diff1 if valid1 else None
            
        if not valid0 and not valid1:
            return -1
            
        # BFS to find the shortest path to all reachable states in the dihedral group D_n
        # State representation: (has_reversed, shift)
        dist = [[-1] * n for _ in range(2)]
        queue = deque([(0, 0)])
        dist[0][0] = 0
        
        while queue:
            hr, shift = queue.popleft()
            d = dist[hr][shift]
            
            # Transition 1: Apply Left Rotate (L)
            next_hr1, next_shift1 = hr, (shift + 1) % n
            if dist[next_hr1][next_shift1] == -1:
                dist[next_hr1][next_shift1] = d + 1
                queue.append((next_hr1, next_shift1))
                
            # Transition 2: Apply Reverse (R)
            next_hr2, next_shift2 = 1 - hr, (n - shift) % n
            if dist[next_hr2][next_shift2] == -1:
                dist[next_hr2][next_shift2] = d + 1
                queue.append((next_hr2, next_shift2))
                
        ans = float('inf')
        if valid0 and dist[0][cand0_shift] != -1:
            ans = min(ans, dist[0][cand0_shift])
        if valid1 and dist[1][cand1_shift] != -1:
            ans = min(ans, dist[1][cand1_shift])
            
        return ans if ans != float('inf') else -1