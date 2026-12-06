"""
Given two integers n and k, return all possible combinations of k numbers chosen from the range [1, n].

You may return the answer in any order.



Example 1:

Input: n = 4, k = 2
Output: [[1,2],[1,3],[1,4],[2,3],[2,4],[3,4]]
Explanation: There are 4 choose 2 = 6 total combinations.
Note that combinations are unordered, i.e., [1,2] and [2,1] are considered to be the same combination.
Example 2:

Input: n = 1, k = 1
Output: [[1]]
Explanation: There is 1 choose 1 = 1 total combination.


Constraints:

1 <= n <= 20
1 <= k <= n
"""


class Solution:
    def combine(self, n: int, k: int) -> list[list[int]]:
        """Optimize memory using backtracking and avoid list duplicates"""
        result = list()
        current = list()
        sampling_list = [num for num in range(1, n + 1)]

        def recursion(result, current, sampling_list, k: int, idx: int):
            # If we have a combination, append to the result list
            if k == 0:
                # add the result
                result.append(current[:])
                return

            # continue sampling
            for i in range(idx, len(sampling_list) - k + 1):
                current.append(sampling_list[i])

                recursion(result, current, sampling_list, k - 1, i + 1)

                current.pop()

        recursion(result, current, sampling_list, k, 0)

        return result

    def combineUnoptimized(self, n: int, k: int) -> list[list[int]]:
        result = list()

        sampling_list = [num for num in range(1, n + 1)]

        def recursion(
            current_combination: list,
            current_list: list,
            k: int,
            result_list: list[list[int]],
        ):
            # If we have a combination, append to the result list
            if k == 0:
                return result_list.append(current_combination)

            # If we do not have a combination, and no pick left (dead end): return (not usefull has the initial sampling take this into consideration)
            # elif len(current_list) == 0:
            #     return

            # else: continue sampling
            for i in range(len(current_list) - k + 1):
                # Copy the combination to avoid mutating other recursion result
                new_combination = current_combination[:]

                # Append the new number to the combination
                new_combination.append(current_list[i])

                # Copy the list without the number and the previous to avoid duplicates has they are already called in the for loop
                new_list = current_list[i + 1 :]

                recursion(new_combination, new_list, k - 1, result_list)

        recursion([], sampling_list, k, result)

        return result


if __name__ == "__main__":
    solver = Solution()
    n = 4
    k = 2
    print(solver.combine(n, k))
