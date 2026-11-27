class Solution:
    def totalStrength(self, strength: List[int]) -> int:
        MOD = 10**9 + 7
        n = len(strength)
        left = [-1] * n
        right = [n] * n
        st: List[int] = []
        for i, x in enumerate(strength):
            while st and strength[st[-1]] >= x:
                right[st.pop()] = i
            if st:
                left[i] = st[-1]
            st.append(i)

        pref = [0] * (n + 1)
        for i, x in enumerate(strength):
            pref[i + 1] = (pref[i] + x) % MOD
        pp = [0] * (n + 2)
        for i in range(n + 1):
            pp[i + 1] = (pp[i] + pref[i]) % MOD

        ans = 0
        for i, x in enumerate(strength):
            l, r = left[i], right[i]
            l_cnt = i - l
            r_cnt = r - i
            pos = (pp[r + 1] - pp[i + 1]) % MOD
            neg = (pp[i + 1] - pp[l + 1]) % MOD
            sub_sum = (l_cnt * pos - r_cnt * neg) % MOD
            ans = (ans + x * sub_sum) % MOD
        return ans
