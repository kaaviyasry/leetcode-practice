class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        ans=[]
        n=len(s)
        for i in range(len(s)):
            if s[i]==s[n-i-1]:
                ans.append(i)
        if len(ans)>0:
            return min(ans)
        return -1
        