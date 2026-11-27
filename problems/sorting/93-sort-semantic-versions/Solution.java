class Solution {
    public String[] sortVersions(String[] versions) {
        int n = versions.length;
        int[][] keys = new int[n][];
        Integer[] idx = new Integer[n];
        for (int i = 0; i < n; i++) {
            idx[i] = i;
            String[] segs = versions[i].split("\\.");
            int end = segs.length;
            int[] nums = new int[end];
            for (int j = 0; j < end; j++) {
                nums[j] = Integer.parseInt(segs[j]);
            }
            while (end > 0 && nums[end - 1] == 0) {
                end--;
            }
            keys[i] = Arrays.copyOf(nums, end);
        }
        Arrays.sort(idx, (a, b) -> {
            int[] ka = keys[a], kb = keys[b];
            int lim = Math.min(ka.length, kb.length);
            for (int i = 0; i < lim; i++) {
                if (ka[i] != kb[i]) return Integer.compare(ka[i], kb[i]);
            }
            if (ka.length != kb.length) return Integer.compare(ka.length, kb.length);
            String sa = versions[a], sb = versions[b];
            if (sa.length() != sb.length()) return Integer.compare(sa.length(), sb.length());
            return sa.compareTo(sb);
        });
        String[] res = new String[n];
        for (int i = 0; i < n; i++) res[i] = versions[idx[i]];
        return res;
    }
}
