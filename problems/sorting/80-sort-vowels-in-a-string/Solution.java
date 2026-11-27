class Solution {
    public String sortVowels(String s) {
        String order = "AEIOUaeiou";
        int[] cnt = new int[128];
        int n = s.length();
        char[] arr = s.toCharArray();
        for (char c : arr) {
            if (order.indexOf(c) >= 0) {
                cnt[c]++;
            }
        }
        int p = 0;
        for (int i = 0; i < n; i++) {
            if (order.indexOf(arr[i]) >= 0) {
                while (cnt[order.charAt(p)] == 0) {
                    p++;
                }
                char v = order.charAt(p);
                arr[i] = v;
                cnt[v]--;
            }
        }
        return new String(arr);
    }
}
