from typing import List
class Solution:
    def generate_parenthesis(self, n: int)-> List[str]:
        stack = [] # need this to keep track of the parenthesis
        res = []

        def backtrack(openN, closedN):
            if openN == closedN == n:
                res.append("".join(stack))

            if openN < n:
                stack.append("(") # made choice
                backtrack(openN + 1, closedN) # Explore choice
                stack.pop() # undo the choice

            if closedN < openN:
                stack.append(")") # made choice
                backtrack(openN, closedN + 1) # explore choice
                stack.pop()# undo the choice


        backtrack(0,0)
        return res


sol = Solution()
print(sol.generate_parenthesis(3))
