
class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        left = 0
        total = 0
        minLength = float('inf')

        for right in range(len(nums)):
            total += nums[right]

            while total >= target:
                currentLength = right - left + 1
                minLength = min(minLength, currentLength)

                total -= nums[left]
                left += 1

        if minLength == float('inf'):
            return 0

        return minLength
