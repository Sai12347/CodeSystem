class Solution:
    def snapshotQueries(self, length: int, updates: List[List[int]], queries: List[List[int]]) -> List[int]:
        ans = []
        for q_idx, q_snap in queries:
            val = 0
            for u_snap, u_idx, u_val in updates:
                if u_snap > q_snap:
                    break
                if u_idx == q_idx:
                    val = u_val
            ans.append(val)
        return ans
