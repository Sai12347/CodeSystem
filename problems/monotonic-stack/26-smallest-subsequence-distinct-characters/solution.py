class Solution:
    def smallestSubsequence(self, s: str) -> str:
        last = {c: i for i, c in enumerate(s)}
        st: List[str] = []
        in_st = set()
        for i, c in enumerate(s):
            if c in in_st:
                continue
            while st and st[-1] > c and last[st[-1]] > i:
                in_st.remove(st.pop())
            st.append(c)
            in_st.add(c)
        return "".join(st)
