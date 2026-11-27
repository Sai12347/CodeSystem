class Solution {
    public List<List<Integer>> minimumAbsDifference(int[] arr) {
        int[] s = Arrays.copyOf(arr, arr.length);
        Arrays.sort(s);
        int minDiff = Integer.MAX_VALUE;
        for (int i = 0; i < s.length - 1; i++) {
            int diff = s[i + 1] - s[i];
            if (diff < minDiff) {
                minDiff = diff;
            }
        }
        List<List<Integer>> res = new ArrayList<>();
        for (int i = 0; i < s.length - 1; i++) {
            if (s[i + 1] - s[i] == minDiff) {
                res.add(Arrays.asList(s[i], s[i + 1]));
            }
        }
        return res;
    }
}
