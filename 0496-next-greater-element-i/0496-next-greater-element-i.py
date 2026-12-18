class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:

        ans = []

        for i in nums1:
            found = False

            for j in range(len(nums2)):
                if nums2[j] == i:
                    for k in range(j + 1, len(nums2)):
                        if nums2[k] > i:
                            ans.append(nums2[k])
                            found = True
                            break
                    break

            if not found:
                ans.append(-1)

        return ans