class Solution:
    def getCollisionTimes(self, cars: List[List[int]]) -> List[float]:
        n = len(cars)
        res = [-1.0] * n
        st = []
        for i in range(n - 1, -1, -1):
            pos, spd = cars[i]
            while st:
                j = st[-1]
                pos_j, spd_j = cars[j]
                if spd <= spd_j:
                    st.pop()
                else:
                    t = (pos_j - pos) / (spd - spd_j)
                    if res[j] > 0.0 and t >= res[j]:
                        st.pop()
                    else:
                        res[i] = t
                        break
            st.append(i)
        return res
