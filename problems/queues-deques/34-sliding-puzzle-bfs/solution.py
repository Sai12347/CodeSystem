class Solution:
    def slidingPuzzle(self, board: List[List[int]]) -> int:
        from collections import deque
        target = "123450"
        start = "".join(str(board[r][c]) for r in range(2) for c in range(3))
        if start == target:
            return 0
        neighbors = {
            0: (1, 3), 1: (0, 2, 4), 2: (1, 5),
            3: (0, 4), 4: (1, 3, 5), 5: (2, 4)
        }
        q = deque([(start, start.index('0'), 0)])
        seen = {start}
        while q:
            state, zero_idx, steps = q.popleft()
            if state == target:
                return steps
            s_list = list(state)
            for next_idx in neighbors[zero_idx]:
                s_list[zero_idx], s_list[next_idx] = s_list[next_idx], s_list[zero_idx]
                nxt = "".join(s_list)
                if nxt not in seen:
                    seen.add(nxt)
                    q.append((nxt, next_idx, steps + 1))
                s_list[zero_idx], s_list[next_idx] = s_list[next_idx], s_list[zero_idx]
        return -1
