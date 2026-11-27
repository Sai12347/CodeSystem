class Solution {
    public int minimumRefill(int[] plants, int capacityA, int capacityB) {
        int left = 0, right = plants.length - 1;
        int waterA = capacityA, waterB = capacityB;
        int refills = 0;
        while (left < right) {
            if (waterA < plants[left]) {
                refills++;
                waterA = capacityA;
            }
            waterA -= plants[left++];

            if (waterB < plants[right]) {
                refills++;
                waterB = capacityB;
            }
            waterB -= plants[right--];
        }
        if (left == right && Math.max(waterA, waterB) < plants[left]) {
            refills++;
        }
        return refills;
    }
}
