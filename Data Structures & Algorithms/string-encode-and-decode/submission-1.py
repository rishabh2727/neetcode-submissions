class Solution:

    def encode(self, strs: List[str]) -> str:
        if not strs:
            return ""
        res = []
        for s in strs:
            res.append(str(len(s)))
            res.append("/")
            res.append(s)
        return "".join(res)
    
        
# ['rish",'sam',"john"]
# "4/rish3/sam4/john"
# how to encode it in such a way that it can be decoded?
# length followed by the string then a separator, repeat.

# "4/rish3/sam4/john"
    def decode(self, s: str) -> List[str]:
        # read the length, length could be a two digit number
        res = []
        i = 0
        while i < len(s):
            j = i
            while s[j] != "/":
                j += 1
            length = int(s[i:j])
            i = j+1
            original_str = s[i:i+length]
            res.append(original_str)
            i = i + length
    
        return res
        



            

