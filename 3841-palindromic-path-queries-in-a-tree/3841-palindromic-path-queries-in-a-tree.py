import sys

# Increase recursion depth for deep trees
sys.setrecursionlimit(200000)

class Solution:
    def palindromePath(self, n: int, edges: list[list[int]], s: str, queries: list[str]) -> list[bool]:
        adj = [[] for _ in range(n)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)
            
        chars = list(s)
        
        # LCA and Euler Tour precomputation
        LOG = 18
        up = [[0] * LOG for _ in range(n)]
        depth = [0] * n
        tin = [0] * n
        tout = [0] * n
        timer = 0
        
        def dfs(u, p, d):
            nonlocal timer
            tin[u] = timer
            timer += 1
            depth[u] = d
            up[u][0] = p
            for i in range(1, LOG):
                up[u][i] = up[up[u][i - 1]][i - 1]
            for v in adj[u]:
                if v != p:
                    dfs(v, u, d + 1)
            tout[u] = timer - 1
            
        dfs(0, 0, 0)
        
        def lca(u, v):
            if depth[u] < depth[v]:
                u, v = v, u
            for i in range(LOG - 1, -1, -1):
                if depth[u] - (1 << i) >= depth[v]:
                    u = up[u][i]
            if u == v:
                return u
            for i in range(LOG - 1, -1, -1):
                if up[u][i] != up[v][i]:
                    u = up[u][i]
                    v = up[v][i]
            return up[u][0]

        # Fenwick Tree for Range XOR updates and Point queries
        tree = [0] * (n + 2)
        
        def fw_update(idx, val):
            idx += 1
            while idx <= n:
                tree[idx] ^= val
                idx += idx & (-idx)
                
        def fw_query(idx):
            idx += 1
            res = 0
            while idx > 0:
                res ^= tree[idx]
                idx -= idx & (-idx)
            return res
            
        def range_xor(l, r, val):
            fw_update(l, val)
            fw_update(r + 1, val)
            
        # Initialize Fenwick tree with character bitmasks across subtrees
        for u in range(n):
            mask_val = 1 << (ord(chars[u]) - ord('a'))
            range_xor(tin[u], tout[u], mask_val)
            
        ans = []
        for q in queries:
            parts = q.split()
            if parts[0] == "update":
                u = int(parts[1])
                c = parts[2]
                old_c = chars[u]
                if old_c != c:
                    old_mask = 1 << (ord(old_c) - ord('a'))
                    new_mask = 1 << (ord(c) - ord('a'))
                    diff_mask = old_mask ^ new_mask
                    range_xor(tin[u], tout[u], diff_mask)
                    chars[u] = c
            else:
                u = int(parts[1])
                v = int(parts[2])
                l = lca(u, v)
                
                mask_u = fw_query(tin[u])
                mask_v = fw_query(tin[v])
                char_lca = 1 << (ord(chars[l]) - ord('a'))
                
                path_mask = mask_u ^ mask_v ^ char_lca
                
                # Check if path_mask has at most one bit set (palindrome condition)
                if path_mask == 0 or (path_mask & (path_mask - 1)) == 0:
                    ans.append(True)
                else:
                    ans.append(False)
                    
        return ans