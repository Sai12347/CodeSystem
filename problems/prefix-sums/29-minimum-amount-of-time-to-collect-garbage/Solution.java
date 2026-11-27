class Solution {
    public int garbageCollection(String[] garbage, int[] travel) {
        int lastM = 0, lastP = 0, lastG = 0;
        int pickup = 0;
        for (int i = 0; i < garbage.length; i++) {
            String g = garbage[i];
            pickup += g.length();
            for (int j = 0; j < g.length(); j++) {
                char c = g.charAt(j);
                if (c == 'M') lastM = i;
                else if (c == 'P') lastP = i;
                else lastG = i;
            }
        }
        int total = pickup;
        int pref = 0;
        for (int i = 1; i <= travel.length; i++) {
            pref += travel[i - 1];
            if (i == lastM) total += pref;
            if (i == lastP) total += pref;
            if (i == lastG) total += pref;
        }
        return total;
    }
}
