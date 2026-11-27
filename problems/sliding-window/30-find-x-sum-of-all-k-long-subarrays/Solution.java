class Solution {
    public int[] findXSum(int[] nums, int k, int x) {
        int n = nums.length;
        int[] freq = new int[51];
        int[] ans = new int[n - k + 1];
        for (int i = 0; i < n; i++) {
            freq[nums[i]]++;
            if (i >= k) {
                freq[nums[i - k]]--;
            }
            if (i >= k - 1) {
                List<int[]> items = new ArrayList<>();
                for (int v = 1; v <= 50; v++) {
                    if (freq[v] > 0) {
                        items.add(new int[]{freq[v], v});
                    }
                }
                items.sort((a, b) -> a[0] != b[0] ? Integer.compare(b[0], a[0]) : Integer.compare(b[1], a[1]));
                int sum = 0;
                int limit = Math.min(x, items.size());
                for (int j = 0; j < limit; j++) {
                    sum += items.get(j)[0] * items.get(j)[1];
                }
                ans[i - k + 1] = sum;
            }
        }
        return ans;
    }
}
