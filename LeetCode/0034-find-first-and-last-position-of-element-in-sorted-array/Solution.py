class Solution:
    def searchRange(self, nums: List[int], target: int) -> List[int]:
        def search(value):
            left = 0
            right = len(nums)

            while left < right:
                mid = (left + right) // 2

                if nums[mid] < value:
                    left = mid + 1
                else:
                    right = mid

            return left

        start = search(target)
        end = search(target + 1) - 1

        if start <= end:
            return [start, end]

        return [-1, -1]