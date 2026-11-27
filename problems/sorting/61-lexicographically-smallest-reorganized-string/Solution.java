class Solution {
    public String lexSmallestReorganize(String s) {
        int n = s.length();
        int[] cnt = new int[26];
        int maxFreq = 0;
        for (int i = 0; i < n; i++) {
            int c = s.charAt(i) - 'a';
            cnt[c]++;
            if (cnt[c] > maxFreq) {
                maxFreq = cnt[c];
            }
        }
        if (maxFreq > (n + 1) / 2) {
            return "";
        }
        PriorityQueue<int[]> maxHeap = new PriorityQueue<>((a, b) -> {
            if (a[0] != b[0]) {
                return Integer.compare(b[0], a[0]);
            }
            return Integer.compare(a[1], b[1]);
        });
        for (int c = 0; c < 26; c++) {
            if (cnt[c] > 0) {
                maxHeap.offer(new int[]{cnt[c], c});
            }
        }
        StringBuilder sb = new StringBuilder(n);
        int prev = -1;
        for (int pos = 0; pos < n; pos++) {
            int rem = n - pos;
            while (!maxHeap.isEmpty() && maxHeap.peek()[0] != cnt[maxHeap.peek()[1]]) {
                maxHeap.poll();
            }
            int pick = -1;
            if ((rem & 1) == 1 && !maxHeap.isEmpty() && maxHeap.peek()[0] == (rem + 1) / 2) {
                pick = maxHeap.peek()[1];
            } else {
                for (int c = 0; c < 26; c++) {
                    if (cnt[c] > 0 && c != prev) {
                        pick = c;
                        break;
                    }
                }
            }
            sb.append((char) ('a' + pick));
            cnt[pick]--;
            if (cnt[pick] > 0) {
                maxHeap.offer(new int[]{cnt[pick], pick});
            }
            prev = pick;
        }
        return sb.toString();
    }
}
