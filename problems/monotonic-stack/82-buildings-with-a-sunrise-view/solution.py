class Solution:
    def findSunriseBuildings(self, heights: List[int]) -> List[int]:
        st = []
        for i, h in enumerate(heights):
            if not st or h > heights[st[-1]]:
                st.append(i)
        return st
