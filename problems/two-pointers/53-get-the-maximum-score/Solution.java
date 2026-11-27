class Solution {
    public int maxSum(int[] nums1, int[] nums2) {
        long MOD = 1_000_000_007L;
        int i = 0;
        int j = 0;
        int n1 = nums1.length;
        int n2 = nums2.length;
        long s1 = 0;
        long s2 = 0;
        while (i < n1 && j < n2) {
            if (nums1[i] < nums2[j]) {
                s1 += nums1[i++];
            } else if (nums1[i] > nums2[j]) {
                s2 += nums2[j++];
            } else {
                long best = Math.max(s1, s2) + nums1[i];
                s1 = best;
                s2 = best;
                i++;
                j++;
            }
        }
        while (i < n1) {
            s1 += nums1[i++];
        }
        while (j < n2) {
            s2 += nums2[j++];
        }
        return (int) (Math.max(s1, s2) % MOD);
    }
}
