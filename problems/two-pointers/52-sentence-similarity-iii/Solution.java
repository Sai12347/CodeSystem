class Solution {
    public boolean areSentencesSimilar(String sentence1, String sentence2) {
        String[] w1 = sentence1.split(" ");
        String[] w2 = sentence2.split(" ");
        if (w1.length > w2.length) {
            String[] tmp = w1;
            w1 = w2;
            w2 = tmp;
        }
        int n1 = w1.length;
        int n2 = w2.length;
        int i = 0;
        while (i < n1 && w1[i].equals(w2[i])) {
            i++;
        }
        int j = 0;
        while (j < n1 - i && w1[n1 - 1 - j].equals(w2[n2 - 1 - j])) {
            j++;
        }
        return i + j == n1;
    }
}
