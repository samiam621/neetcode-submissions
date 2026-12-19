class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_={}
        t_={}

        for ch in s:
            s_[ch] = 1 + s_.get(ch,0)
            

        for ch in t:
            t_[ch] = 1 + t_.get(ch,0)

        if s_ == t_:
            return True
        return False