class Solution {
    public int[] twoSum(int[] nums, int target) {
        Map<Integer, Integer> ref = new HashMap<>();
        int len = nums.length;
        for (int i = 0; i < len; ++i) {
            int complement = target - nums[i];
            if (ref.containsKey(complement)) {
                return new int[]{ref.get(complement), i};
            }
            ref.put(nums[i], i);
        }
        return new int[2];
    }
}
