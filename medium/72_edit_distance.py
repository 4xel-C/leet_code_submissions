"""
Given two strings word1 and word2, return the minimum number of operations required to convert word1 to word2.

You have the following three operations permitted on a word:

Insert a character
Delete a character
Replace a character


Example 1:

Input: word1 = "horse", word2 = "ros"
Output: 3
Explanation:
horse -> rorse (replace 'h' with 'r')
rorse -> rose (remove 'r')
rose -> ros (remove 'e')
Example 2:

Input: word1 = "intention", word2 = "execution"
Output: 5
Explanation:
intention -> inention (remove 't')
inention -> enention (replace 'i' with 'e')
enention -> exention (replace 'n' with 'x')
exention -> exection (replace 'n' with 'c')
exection -> execution (insert 'u')
"""


class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        """Strategy: Build a 2D matrix fo size m * n, where matrix[m, n] defines the minimum
        number of steps to transform subset word1[:m] into subset word2[:m].
        """
        m = len(word1)
        n = len(word2)

        result = [[0 for _ in range(n + 1)] for _ in range(m + 1)]

        # initialize first line and column, transform 0 into word2[:m] require m steps
        for i, row in enumerate(result):
            row[0] = i

        for col in range(len(result[0])):
            result[0][col] = col

        # Fill the grid with different possibilities
        for i in range(1, m + 1):
            for j in range(1, n + 1):
                # 1) if letter m, n are equal, then no modification from the previous subset
                if word1[i - 1] == word2[j - 1]:
                    result[i][j] = result[i - 1][j - 1]

                else:
                    # 2) i not equal, then either addition, deletion or replacement, choosing the minimum steps
                    addition = result[i - 1][j] + 1
                    deletion = result[i][j - 1] + 1
                    replacement = result[i - 1][j - 1] + 1

                    result[i][j] = min(addition, deletion, replacement)

        return result[m][n]


if __name__ == "__main__":
    solver = Solution()

    word1 = "horse"
    word2 = "ros"

    print(solver.minDistance(word1, word2))
