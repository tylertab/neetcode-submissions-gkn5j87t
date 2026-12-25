class Solution:
    def countConsistentStrings(self, allowed: str, words: List[str]) -> int:
        a = set()
        for c in allowed:
            a.add(c)
        out = len(words)
        for word in words:
            for c in word:
                if c not in a:
                    out -= 1
                    break
        return out

        