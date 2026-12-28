class Solution:
    def countCharacters(self, words: List[str], chars: str) -> int:
        count = Counter(chars)
        res = 0
        for word in words:
            res += len(word)
            wm = Counter(word)
            for k in wm:
                if wm[k] > count.get(k,0):
                    res -= len(word)
                    break

            
        return res