class Solution:
    def maximumSubarraySum(self, nums: list[int], k: int) -> int:
        seen = set()
        left = 0
        window_sum = 0
        best = 0

        for right in range(len(nums)):
            # shrink from the left until nums[right] is no longer a duplicate
            while nums[right] in seen:
                seen.remove(nums[left])
                window_sum -= nums[left]
                left += 1

            seen.add(nums[right])
            window_sum += nums[right]

            # keep the window at most size k
            if right - left + 1 > k:
                seen.remove(nums[left])
                window_sum -= nums[left]
                left += 1

            # window is exactly k and all are distinct 
            if right - left + 1 == k:
                best = max(best, window_sum)

        return best