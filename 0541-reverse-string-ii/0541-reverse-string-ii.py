class Solution:
    def reverseStr(self, s: str, k: int) -> str:
        ans = ''
        rev = True

        for i in range(0, len(s), k):
            if rev:
                ans += s[i:i+k][::-1]
            else:
                ans += s[i:i+k]
            rev = not rev

        return ans