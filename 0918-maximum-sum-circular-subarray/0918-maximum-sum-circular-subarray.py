class Solution:
    def maxSubarraySumCircular(self, nums: list[int]) -> int:
        total = 0
        cur_max = 0
        cur_min = 0
        max_sum = nums[0]   # best normal subarray (non-empty)
        min_sum = nums[0]   # worst normal subarray (non-empty)

        for num in nums:
            total += num

            # Kadane for maximum
            cur_max = cur_max + num if cur_max > 0 else num
            if cur_max > max_sum:
                max_sum = cur_max

            # Kadane for minimum
            cur_min = cur_min + num if cur_min < 0 else num
            if cur_min < min_sum:
                min_sum = cur_min

        # all numbers negative: wrapping would mean an empty subarray, which is not allowed
        if max_sum < 0:
            return max_sum

        wrap_sum = total - min_sum
        return max_sum if max_sum > wrap_sum else wrap_sum
        