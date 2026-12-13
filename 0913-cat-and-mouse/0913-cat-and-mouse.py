from collections import deque


class Solution:
    MOUSE_TURN = 0
    CAT_TURN = 1
    DRAW = 0
    MOUSE_WIN = 1
    CAT_WIN = 2

    def catMouseGame(self, graph: list[list[int]]) -> int:
        n = len(graph)
        # state[m][c][turn]: 0 = draw/undecided, 1 = mouse win, 2 = cat win
        state = [[[self.DRAW] * 2 for _ in range(n)] for _ in range(n)]
        deg = [[[0] * 2 for _ in range(n)] for _ in range(n)]

        for m in range(n):
            for c in range(n):
                deg[m][c][self.MOUSE_TURN] = len(graph[m])
                deg[m][c][self.CAT_TURN] = sum(1 for nxt in graph[c] if nxt != 0)

        queue: deque[tuple[int, int, int, int]] = deque()

        # Seed known terminal states
        for i in range(n):
            if i == 0:
                continue
            for turn in (self.MOUSE_TURN, self.CAT_TURN):
                # Mouse at hole 0 -> Mouse wins
                if state[0][i][turn] == self.DRAW:
                    state[0][i][turn] = self.MOUSE_WIN
                    queue.append((0, i, turn, self.MOUSE_WIN))

                # Cat and Mouse on the same non-hole node -> Cat wins
                if state[i][i][turn] == self.DRAW:
                    state[i][i][turn] = self.CAT_WIN
                    queue.append((i, i, turn, self.CAT_WIN))

        def parents(m: int, c: int, turn: int) -> list[tuple[int, int, int]]:
            res: list[tuple[int, int, int]] = []
            if turn == self.CAT_TURN:
                # Current state has CAT_TURN, so previous move was by MOUSE_TURN (`m` changed)
                prev_turn = self.MOUSE_TURN
                for pm in graph[m]:
                    res.append((pm, c, prev_turn))
            else:
                # Current state has MOUSE_TURN, so previous move was by CAT_TURN (`c` changed)
                prev_turn = self.CAT_TURN
                if c != 0:
                    for pc in graph[c]:
                        if pc != 0:
                            res.append((m, pc, prev_turn))
            return res

        while queue:
            m, c, turn, win = queue.popleft()

            for pm, pc, prev_turn in parents(m, c, turn):
                if state[pm][pc][prev_turn] != self.DRAW:
                    continue

                mover_wins = (prev_turn == self.MOUSE_TURN and win == self.MOUSE_WIN) or (
                    prev_turn == self.CAT_TURN and win == self.CAT_WIN
                )

                if mover_wins:
                    state[pm][pc][prev_turn] = win
                    queue.append((pm, pc, prev_turn, win))
                else:
                    deg[pm][pc][prev_turn] -= 1
                    if deg[pm][pc][prev_turn] == 0:
                        forced_winner = (
                            self.CAT_WIN if prev_turn == self.MOUSE_TURN else self.MOUSE_WIN
                        )
                        state[pm][pc][prev_turn] = forced_winner
                        queue.append((pm, pc, prev_turn, forced_winner))

        return state[1][2][self.MOUSE_TURN]