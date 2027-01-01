# Created by aditya-m-mishra at 2027/01/01 13:00
# leetgo: 1.5.2
# https://leetcode.com/problems/count-integers-with-even-digit-sum/

from typing import *
from leetgo_py import *

# @lc code=begin


class Solution:
    def countEven(self, num: int) -> int:
        count = 0
        for i in range(1, num + 1):
            if sum(int(digit) for digit in str(i)) % 2 == 0:
                count += 1
        return count


# @lc code=end

if __name__ == "__main__":
    num: int = deserialize("int", read_line())
    ans = Solution().countEven(num)
    print("\noutput:", serialize(ans, "integer"))
