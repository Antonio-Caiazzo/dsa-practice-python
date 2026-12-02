class Solution:
    def numSubarrayProductLessThanK(self, nums: list[int], k: int) -> int:

        left = 0
        result = 0
        window = 1
        for right in range(len(nums)):

            window *= nums[right]

            while left < right and window >= k:
                window /= nums[left]
                left += 1
            
            if window < k:
                result += (right - left + 1)


        return result


        