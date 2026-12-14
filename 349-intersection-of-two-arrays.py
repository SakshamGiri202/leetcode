class Solution:
    def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:
        res = set()

        if nums1 == nums2:
            return nums1


        for n, m in zip(nums1, nums2):
            if len(nums1) > len(nums2):
                if m in nums1:
                    res.add(m)
            elif len(nums1) < len(nums2):
                if n  in nums2:
                    res.add(n)
            elif len(nums1) == len(nums2):
                if n in nums2:
                    res.add(n)
                # elif m in nums2:
                #     res.add(m)
            else:
                return list(res)

        return list(res)
