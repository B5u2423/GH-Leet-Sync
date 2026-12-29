class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        l1 = len(word1)
        l2 = len(word2)
        shorter = min(l1, l2)
        longer = max(l1, l2)
        res = ""
        for i in range(shorter):
            res += (word1[i] + word2[i])
        if longer > shorter:
            if longer == l1:
                res += word1[shorter:]
            else:
                res += word2[shorter:]
        return res
