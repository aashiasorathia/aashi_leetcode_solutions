from collections import defaultdict
from typing import List

class Solution:
    def subarraysWithKDistinct(self, nums: List[int], k: int) -> int:
        def at_most(limit: int) -> int:
            count = defaultdict(int)
            left = total = 0

            for right, num in enumerate(nums):
                count[num] += 1

                while len(count) > limit:
                    count[nums[left]] -= 1
                    if count[nums[left]] == 0:
                        del count[nums[left]]
                    left += 1

                total += right - left + 1  # valid subarrays ending at right

            return total

        return at_most(k) - at_most(k - 1)