class Solution {
    public int minTransformationSteps(String beginWord, String endWord, List<String> wordList) {
        Set<String> words = new HashSet<>(wordList);
        if (!words.contains(endWord)) return -1;
        Queue<String> q = new ArrayDeque<>();
        Set<String> seen = new HashSet<>();
        q.offer(beginWord);
        seen.add(beginWord);
        int steps = 0;
        while (!q.isEmpty()) {
            int sz = q.size();
            for (int k = 0; k < sz; k++) {
                String cur = q.poll();
                if (cur.equals(endWord)) return steps;
                char[] arr = cur.toCharArray();
                for (int i = 0; i < arr.length; i++) {
                    char orig = arr[i];
                    for (char c = 'a'; c <= 'z'; c++) {
                        if (c != orig) {
                            arr[i] = c;
                            String nxt = new String(arr);
                            if (words.contains(nxt) && seen.add(nxt)) {
                                q.offer(nxt);
                            }
                        }
                    }
                    arr[i] = orig;
                }
            }
            steps++;
        }
        return -1;
    }
}
