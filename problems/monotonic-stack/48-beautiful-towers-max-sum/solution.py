class Solution:
    def maximumSumOfHeights(self, maxHeights: List[int]) -> int:
        n = len(maxHeights)
        pref = [0] * n
        st: List[int] = []
        for i, h in enumerate(maxHeights):
            while st and maxHeights[st[-1]] >= h:
                st.pop()
            if st:
                prev = st[-1]
                pref[i] = pref[prev] + (i - prev) * h
            else:
                pref[i] = (i + 1) * h
            st.append(i)

        suff = [0] * n
        st.clear()
        for i in range(n - 1, -1, -1):
            h = maxHeights[i]
            while st and maxHeights[st[-1]] >= h:
                st.pop()
            if st:
                nxt = st[-1]
                suff[i] = suff[nxt] + (nxt - i) * h
            else:
                suff[i] = (n - i) * h
            st.append(i)

        best = 0
        for i in range(n):
            total = pref[i] + suff[i] - maxHeights[i]
            if total > best:
                best = total
        return best
