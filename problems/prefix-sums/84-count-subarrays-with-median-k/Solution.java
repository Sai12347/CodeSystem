class Solution {
    public int countSubarrays(int[] nums, int k) {
        int n = nums.length;
        int pos = 0;
        for (int i = 0; i < n; i++) {
            if (nums[i] == k) {
                pos = i;
                break;
            }
        }
        Map<Integer, Integer> leftCnt = new HashMap<>();
        int bal = 0;
        for (int i = pos; i >= 0; i--) {
            if (nums[i] > k) {
                bal++;
            } else if (nums[i] < k) {
                bal--;
            }
            leftCnt.merge(bal, 1, Integer::sum);
        }
        int ans = 0;
        bal = 0;
        for (int i = pos; i < n; i++) {
            if (nums[i] > k) {
                bal++;
            } else if (nums[i] < k) {
                bal--;
            }
            ans += leftCnt.getOrDefault(-bal, 0) + leftCnt.getOrDefault(1 - bal, 0);
        }
        return ans;
    }
}
