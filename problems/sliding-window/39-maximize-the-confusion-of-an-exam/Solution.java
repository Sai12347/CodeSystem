class Solution {
    public int maxConsecutiveAnswers(String answerKey, int k) {
        int l = 0, cntT = 0, cntF = 0, best = 0;
        for (int r = 0; r < answerKey.length(); r++) {
            if (answerKey.charAt(r) == 'T') cntT++;
            else cntF++;
            while (cntT > k && cntF > k) {
                if (answerKey.charAt(l) == 'T') cntT--;
                else cntF--;
                l++;
            }
            if (r - l + 1 > best) best = r - l + 1;
        }
        return best;
    }
}
