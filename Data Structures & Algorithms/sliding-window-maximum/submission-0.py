class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        result = []
        max_val = float('-inf')
        i = 0

        for j in range(len(nums)):

            if j - i + 1 > k:
                if nums[i] == max_val:
                    max_val = max(nums[i+1:j+1])

                i += 1

            max_val = max(max_val, nums[j])

            if j - i + 1 == k:
                result.append(max_val)

        return result
        