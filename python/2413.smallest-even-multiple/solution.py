# Created by aditya-m-mishra at 2027/01/01 12:49
# leetgo: 1.5.2
# https://leetcode.com/problems/smallest-even-multiple/

from typing import *
from leetgo_py import *

# @lc code=begin


class Solution:
    def smallestEvenMultiple(self, n: int) -> int:
        if n % 2 == 0:
            return n
        else:
            return n * 2


# @lc code=end

if __name__ == "__main__":
    n: int = deserialize("int", read_line())
    ans = Solution().smallestEvenMultiple(n)
    print("\noutput:", serialize(ans, "integer"))
