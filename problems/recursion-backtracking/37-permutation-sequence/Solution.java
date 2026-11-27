class Solution {
    public String getPermutation(int n, int k) {
        List<Integer> digits = new ArrayList<>(n);
        int fact = 1;
        for (int i = 1; i <= n; i++) {
            digits.add(i);
            if (i < n) fact *= i;
        }
        k--;
        StringBuilder sb = new StringBuilder(n);
        for (int rem = n - 1; rem >= 0; rem--) {
            int idx = k / fact;
            sb.append(digits.remove(idx));
            k %= fact;
            if (rem > 0) fact /= rem;
        }
        return sb.toString();
    }
}
