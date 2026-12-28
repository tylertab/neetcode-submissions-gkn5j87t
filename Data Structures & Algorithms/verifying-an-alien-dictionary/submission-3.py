class Solution:
    def isAlienSorted(self, words: List[str], order: str) -> bool:
        mp = {}
        for i in range(len(order)):
            mp[order[i]] = i
        
        def compareWord(x, y):
            i = 0
            while i < min(len(x),len(y)):
                if x[i] == y[i]:
                    i += 1
                    continue
                if mp[x[i]] < mp[y[i]]:
                    return 1
                else:
                    return - 1
            
            if len(y) > len(x):
                return 1
            
            if len(y) < len(x):
                return -1
            return 0
        
        for i in range(1, len(words)):
            if compareWord(words[i-1],words[i]) == -1:
                return False
        return True
