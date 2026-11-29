class Solution:
    def search(self, nums: List[int], target: int) -> int:
        '''
        l, r = 0, len(nums) - 1
        while l <= r:
            mid = (l + r) // 2
            if nums[mid] == target:
                return mid
            if nums[mid] < target:
                l = mid + 1
            else:
                r = mid - 1
        return -1
        '''


        # === recursive ===
        def binary_search(left, right):
            mid = (left + right) // 2
            if left > right:
                return -1
            if nums[mid] == target:
                return mid
            return 1 + binary_search(mid + 1, right) + binary_search(left, mid - 1)
        return binary_search(0, len(nums) - 1)
        # =================