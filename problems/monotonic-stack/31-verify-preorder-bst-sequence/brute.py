class Solution:
    def verifyPreorder(self, preorder: List[int]) -> bool:
        n = len(preorder)
        work = [(0, n - 1)]
        while work:
            l, r = work.pop()
            if l >= r:
                continue
            root = preorder[l]
            m = l + 1
            while m <= r and preorder[m] < root:
                m += 1
            for k in range(m, r + 1):
                if preorder[k] < root:
                    return False
            work.append((l + 1, m - 1))
            work.append((m, r))
        return True
