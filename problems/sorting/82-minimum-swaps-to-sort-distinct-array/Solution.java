class Solution {
    public int minSwapsDistinct(int[] nums) {
        int n = nums.length;
        Integer[] order = new Integer[n];
        for (int i = 0; i < n; i++) order[i] = i;
        Arrays.sort(order, (a, b) -> Integer.compare(nums[a], nums[b]));
        boolean[] visited = new boolean[n];
        int swaps = 0;
        for (int i = 0; i < n; i++) {
            if (visited[i] || order[i] == i) continue;
            int cycleLen = 0;
            int cur = i;
            while (!visited[cur]) {
                visited[cur] = true;
                cur = order[cur];
                cycleLen++;
            }
            swaps += cycleLen - 1;
        }
        return swaps;
    }
}
