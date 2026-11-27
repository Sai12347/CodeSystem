class Solution {
    public int searchRotatedStrings(String[] words, String target) {
        int lo = 0, hi = words.length - 1;
        while (lo <= hi) {
            int mid = lo + (hi - lo) / 2;
            int cmp = words[mid].compareTo(target);
            if (cmp == 0) {
                return mid;
            }
            if (words[lo].compareTo(words[mid]) <= 0) {
                if (words[lo].compareTo(target) <= 0 && target.compareTo(words[mid]) < 0) {
                    hi = mid - 1;
                } else {
                    lo = mid + 1;
                }
            } else {
                if (words[mid].compareTo(target) < 0 && target.compareTo(words[hi]) <= 0) {
                    lo = mid + 1;
                } else {
                    hi = mid - 1;
                }
            }
        }
        return -1;
    }
}
