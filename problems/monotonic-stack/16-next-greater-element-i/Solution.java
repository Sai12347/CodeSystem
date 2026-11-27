class Solution {
    public int[] nextGreaterElement(int[] nums1, int[] nums2) {
        Map<Integer, Integer> nxt = new HashMap<>(nums2.length * 2);
        int[] st = new int[nums2.length];
        int top = 0;
        for (int x : nums2) {
            while (top > 0 && st[top - 1] < x) {
                nxt.put(st[--top], x);
            }
            st[top++] = x;
        }
        int[] res = new int[nums1.length];
        for (int i = 0; i < nums1.length; i++) {
            res[i] = nxt.getOrDefault(nums1[i], -1);
        }
        return res;
    }
}
