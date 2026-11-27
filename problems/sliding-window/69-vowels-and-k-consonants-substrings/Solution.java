class Solution {
    public long countOfSubstrings(String word, int k) {
        return atLeast(word, k) - atLeast(word, k + 1);
    }
    private int vowelId(char ch) {
        switch (ch) {
            case 'a': return 0;
            case 'e': return 1;
            case 'i': return 2;
            case 'o': return 3;
            case 'u': return 4;
            default: return -1;
        }
    }

    private long atLeast(String word, int minK) {
        int n = word.length();
        int[] vCnt = new int[5];
        int distinctV = 0;
        int consonants = 0;
        int left = 0;
        long total = 0;
        for (int right = 0; right < n; right++) {
            int vid = vowelId(word.charAt(right));
            if (vid >= 0) {
                if (vCnt[vid] == 0) {
                    distinctV++;
                }
                vCnt[vid]++;
            } else {
                consonants++;
            }
            while (distinctV == 5 && consonants >= minK) {
                total += n - right;
                int lvid = vowelId(word.charAt(left++));
                if (lvid >= 0) {
                    vCnt[lvid]--;
                    if (vCnt[lvid] == 0) {
                        distinctV--;
                    }
                } else {
                    consonants--;
                }
            }
        }
        return total;
    }
}
