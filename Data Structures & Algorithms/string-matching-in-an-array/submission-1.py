class Solution:
    def stringMatching(self, words: List[str]) -> List[str]:
        results = []
        for i in range(len(words)):
            for y in range(len(words)):
                if words[i] in words[y] and words[i] != words[y]:
                    results.append(words[i])
        return list(set(results))