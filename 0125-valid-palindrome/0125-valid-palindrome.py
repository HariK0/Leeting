class Solution:
    def isPalindrome(self, s: str) -> bool:
        temp=""
        for ch in s:
            if ch.isalnum():
                temp+=ch.lower()
        n=len(temp)
        p1=0
        p2=n-1
        while p1<p2:
            if temp[p1]==temp[p2]:
                p1+=1
                p2-=1
                continue
            else:
                return False
        return True
