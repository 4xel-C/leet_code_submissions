"""
Given an integer array nums of unique elements, return all possible subsets (the power set).

The solution set must not contain duplicate subsets. Return the solution in any order.



Example 1:

Input: nums = [1,2,3]
Output: [[],[1],[2],[1,2],[3],[1,3],[2,3],[1,2,3]]
Example 2:

Input: nums = [0]
Output: [[],[0]]


Constraints:

1 <= nums.length <= 10
-10 <= nums[i] <= 10
All the numbers of nums are unique.
"""


class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        # function to find all the combination of a n elements
        def recursion(
            num_list: list[int],
            k: int,
            current: list[int],
            result: list[list[int]],
            start_idx: int,
        ) -> list:
            n = len(num_list)

            # prune if impossible combination

            # Base case
            if len(current) == k:
                # return a copy of the list
                result.append(current[:])
                return result

            # Compute the combination
            for i in range(start_idx, len(num_list)):
                current.append(num_list[i])
                recursion(num_list, k, current, result, i + 1)

                # Back track
                current.pop()

            return result

        result = []

        # Compute all the possible length of combinations
        for k in range(len(nums) + 1):
            current_iteration = recursion(nums, k, [], [], 0)

            for subset in current_iteration:
                result.append(subset)

        return result


if __name__ == "__main__":
    solver = Solution()

    nums = [1, 2, 3]
    result = solver.subsets(nums)

    print(result)
