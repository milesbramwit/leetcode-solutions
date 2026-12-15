# Time complexity: O(n!) in the worst case

class Solution(object):
    def totalNQueens(self, n):
        """
        :type n: int
        :rtype: int
        """
        cols, diags, rdiags = set(), set(), set()

        def backtrack(row):
            if row == n:
                return 1

            ans = 0

            for col in range(n):
                diag = row + col
                rdiag = row - col

                if col in cols or diag in diags or rdiag in rdiags:
                    continue

                cols.add(col)
                diags.add(diag)
                rdiags.add(rdiag)

                ans += backtrack(row + 1)

                cols.remove(col)
                diags.remove(diag)
                rdiags.remove(rdiag)

            return ans

        return backtrack(0)
