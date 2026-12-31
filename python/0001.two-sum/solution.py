# Created by aditya-m-mishra at 2026/12/31 12:39
# leetgo: 1.5.2
# https://leetcode.com/problems/two-sum/

from typing import *
from leetgo_py import *

# @lc code=begin


class Solution(object):
    def twoSum(self, nums, target):
        num_map = {}
        for i, num in enumerate(nums):
            complement = target - num
            if complement in num_map:
                return [num_map[complement], i]
            num_map[num] = i


# @lc code=end

if __name__ == "__main__":
    nums: List[int] = deserialize("List[int]", read_line())
    target: int = deserialize("int", read_line())
    ans = Solution().twoSum(nums, target)
    print("\noutput:", serialize(ans, "integer[]"))
