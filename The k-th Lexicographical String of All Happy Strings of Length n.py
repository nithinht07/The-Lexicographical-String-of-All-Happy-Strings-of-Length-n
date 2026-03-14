class Solution:
    def getHappyString(self, n, k):
        result = []
        chars = ['a', 'b', 'c']

        def backtrack(curr):
            if len(result) >= k:
                return

            if len(curr) == n:
                result.append(curr)
                return

            for ch in chars:
                if not curr or curr[-1] != ch:
                    backtrack(curr + ch)

        backtrack("")

        if k <= len(result):
            return result[k-1]
        else:
            return ""