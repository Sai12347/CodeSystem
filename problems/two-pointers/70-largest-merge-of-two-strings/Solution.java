class Solution {
    public String largestMerge(String word1, String word2) {
        int i = 0;
        int j = 0;
        int n1 = word1.length();
        int n2 = word2.length();
        StringBuilder sb = new StringBuilder(n1 + n2);
        while (i < n1 && j < n2) {
            int p = i;
            int q = j;
            while (p < n1 && q < n2 && word1.charAt(p) == word2.charAt(q)) {
                p++;
                q++;
            }
            boolean takeFirst;
            if (p == n1 && q == n2) {
                takeFirst = true;
            } else if (p == n1) {
                takeFirst = false;
            } else if (q == n2) {
                takeFirst = true;
            } else {
                takeFirst = word1.charAt(p) > word2.charAt(q);
            }
            if (takeFirst) {
                sb.append(word1.charAt(i++));
            } else {
                sb.append(word2.charAt(j++));
            }
        }
        while (i < n1) {
            sb.append(word1.charAt(i++));
        }
        while (j < n2) {
            sb.append(word2.charAt(j++));
        }
        return sb.toString();
    }
}
