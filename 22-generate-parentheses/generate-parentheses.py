
class Solution:
    def generateParenthesis(self, n: int) -> list[str]:

        result=[]

        def solve(ind,total,brackets,result):

            if ind >= len(brackets):
                if total == 0:
                    result.append("".join(brackets))
                return

            if total > len(brackets)//2:
                return

            elif total < 0:
                return

            brackets[ind]="("
            sum=total+1

            solve(ind+1,sum,brackets,result)

            brackets[ind]=")"
            sum=total-1

            solve(ind+1,sum,brackets,result)

        ind=0
        total=0
        brackets=[""]*(n*2)

        solve(ind,total,brackets,result)

        return result
