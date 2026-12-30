class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        common = min(len(word1), len(word2))
        chars = []
        for i in range(common):
            chars.append(word1[i])
            chars.append(word2[i])
        chars.append(word1[common:])
        chars.append(word2[common:])
        return ''.join(chars)
