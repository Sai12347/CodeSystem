class Solution:
    def reconstructQueue(self, people: List[List[int]]) -> List[List[int]]:
        arr = sorted(people, key=lambda p: (-p[0], p[1]))
        res = []
        for p in arr:
            res.insert(p[1], p)
        return res
