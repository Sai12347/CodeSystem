class Solution {
    public String[] reorderLogFiles(String[] logs) {
        List<String> letters = new ArrayList<>();
        List<String> digits = new ArrayList<>();
        for (String log : logs) {
            int sp = log.indexOf(' ');
            if (Character.isDigit(log.charAt(sp + 1))) {
                digits.add(log);
            } else {
                letters.add(log);
            }
        }
        letters.sort((a, b) -> {
            int sa = a.indexOf(' ');
            int sb = b.indexOf(' ');
            int cmp = a.substring(sa + 1).compareTo(b.substring(sb + 1));
            if (cmp != 0) return cmp;
            return a.substring(0, sa).compareTo(b.substring(0, sb));
        });
        String[] res = new String[logs.length];
        int idx = 0;
        for (String s : letters) res[idx++] = s;
        for (String s : digits) res[idx++] = s;
        return res;
    }
}
