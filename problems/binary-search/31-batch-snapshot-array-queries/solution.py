class Solution:
    def snapshotQueries(self, length: int, updates: List[List[int]], queries: List[List[int]]) -> List[int]:
        snaps = defaultdict(list)
        vals = defaultdict(list)
        for snap_id, idx, val in updates:
            snaps[idx].append(snap_id)
            vals[idx].append(val)
        ans = []
        for idx, q_snap in queries:
            s_list = snaps.get(idx)
            if not s_list:
                ans.append(0)
            else:
                pos = bisect.bisect_right(s_list, q_snap) - 1
                ans.append(vals[idx][pos] if pos >= 0 else 0)
        return ans
