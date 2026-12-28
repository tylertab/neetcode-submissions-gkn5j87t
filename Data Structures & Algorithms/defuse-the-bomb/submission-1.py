class Solution:
    def decrypt(self, code: List[int], k: int) -> List[int]:
        if k == 0:
            for i in range(len(code)):
                code[i] = 0
            return code
        s = 0
        res = [0] * len(code)
        if k > 0:
            for i in range(k):
                s += code[(i + 1)%len(code)]
        if k < 0:
            for i in range(k, 0):
                s += code[(i)%len(code)]
                
        
        for i in range(len(code)):
            res[i] = s
            if k > 0:
                s -= code[(i + 1)%len(code)]
                s += code[(i + k + 1)%len(code)]
            if k < 0:
                s -= code[(i + k)%len(code)]
                s += code[(i)%len(code)]
        return res
            
