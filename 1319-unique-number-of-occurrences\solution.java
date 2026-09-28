class Solution {
    public boolean uniqueOccurrences(int[] arr) {
        int[] bins = new int[arr.length];
        Map<Integer, Integer> freq = new HashMap<>();
        for (int n : arr) {
            freq.merge(n, 1, Integer::sum);
        }
        for (Map.Entry<Integer, Integer> e : freq.entrySet()) {
            int i = e.getValue() - 1;
            if (bins[i] == 1) return false;
            bins[i] = 1;
        }

        return true;
    }
}
