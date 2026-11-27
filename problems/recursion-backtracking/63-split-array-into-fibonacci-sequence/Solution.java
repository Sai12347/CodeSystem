class Solution {
    public List<Integer> splitIntoFibonacci(String num) {
        int n = num.length();
        for (int i = 1; i <= Math.min(10, n - 2); i++) {
            if (num.charAt(0) == '0' && i > 1) {
                break;
            }
            long first = Long.parseLong(num.substring(0, i));
            if (first > Integer.MAX_VALUE) {
                break;
            }
            for (int j = i + 1; j <= Math.min(i + 10, n - 1); j++) {
                if (num.charAt(i) == '0' && j - i > 1) {
                    break;
                }
                long second = Long.parseLong(num.substring(i, j));
                if (second > Integer.MAX_VALUE) {
                    break;
                }
                List<Integer> seq = new ArrayList<>();
                seq.add((int) first);
                seq.add((int) second);
                int k = j;
                boolean ok = true;
                while (k < n) {
                    long nxtVal = (long) seq.get(seq.size() - 2) + (long) seq.get(seq.size() - 1);
                    if (nxtVal > Integer.MAX_VALUE) {
                        ok = false;
                        break;
                    }
                    String nxtStr = Long.toString(nxtVal);
                    if (!num.startsWith(nxtStr, k)) {
                        ok = false;
                        break;
                    }
                    seq.add((int) nxtVal);
                    k += nxtStr.length();
                }
                if (ok && seq.size() >= 3) {
                    return seq;
                }
            }
        }
        return new ArrayList<>();
    }
}
