class Solution {
    public boolean isAdditiveNumber(String num) {
        int n = num.length();
        for (int i = 1; i < n; i++) {
            if (num.charAt(0) == '0' && i > 1) {
                break;
            }
            BigInteger a0 = new BigInteger(num.substring(0, i));
            for (int j = i + 1; j < n; j++) {
                if (num.charAt(i) == '0' && j - i > 1) {
                    break;
                }
                if (Math.max(i, j - i) > n - j) {
                    break;
                }
                BigInteger a = a0;
                BigInteger b = new BigInteger(num.substring(i, j));
                int k = j;
                while (k < n) {
                    BigInteger sum = a.add(b);
                    String nxt = sum.toString();
                    if (!num.startsWith(nxt, k)) {
                        break;
                    }
                    k += nxt.length();
                    a = b;
                    b = sum;
                }
                if (k == n) {
                    return true;
                }
            }
        }
        return false;
    }
}
