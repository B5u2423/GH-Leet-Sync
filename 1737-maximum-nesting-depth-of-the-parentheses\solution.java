class Solution {
    public int maxDepth(String s) {
        int res = 0;
        Deque<Character> stack = new ArrayDeque<>();
        for (char c : s.toCharArray()) {
            if (c == '(') {
                stack.push(c);
            } 
            if (c == ')') {
                res = Math.max(res, stack.size());
                stack.pop();
            }
        }
        return res;
    }
}
