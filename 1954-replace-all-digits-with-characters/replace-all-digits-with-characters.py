class Solution:
    def replaceDigits(self, s: str) -> str:

        a=list(s)

        for i in range(len(a)):
            if  a[i].isdigit():
                a[i]=chr(ord(a[i-1])+int(a[i]))

        return "".join(a)

        