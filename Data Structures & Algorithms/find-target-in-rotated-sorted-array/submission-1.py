class Solution:
    def search(self, nums: List[int], target: int) -> int:
        res = -1 
        l, r = 0, len(nums) - 1

        while l <= r:
            m = (l + r) // 2
            if nums[m] == target:
                res = m
                break
            if nums[m] < nums[r]: #right sorted case
                if target > nums[m] and target <= nums[r]:
                    l = m + 1
                else: #in unsorted part , left
                    r = m - 1
            else:
                if target >= nums[l] and target < nums[m]:
                    r = m - 1
                else: #in unsorted part, right
                    l = m + 1 
        return res