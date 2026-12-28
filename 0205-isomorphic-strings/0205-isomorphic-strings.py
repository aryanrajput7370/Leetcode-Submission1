class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:


        mp = {}

        if len(s) != len(t):
             return False
        else:
            flag = True

        for i in range(len(s)):
            if s[i] in mp:
                if mp[s[i]] != t[i]:
                    flag = False
                    break
            elif t[i] in mp.values():
                flag = False
                break
            else:
                mp[s[i]] = t[i]

        return flag
        
