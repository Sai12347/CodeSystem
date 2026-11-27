class Solution {
    public int minSwapsPermutation(int[] nums) {
        int n = nums.length;
        boolean[] visited = new boolean[n];
        int swaps = 0;
        for (int i = 0; i < n; i++) {
            if (visited[i] || nums[i] == i) continue;
            int cycleLen = 0;
            int cur = i;
            while (!visited[cur]) {
                visited[cur] = true;
                cur = nums[cur];
                cycleLen++;
            }
            swaps += cycleLen - 1;
        }
        return swaps;
    }
}
