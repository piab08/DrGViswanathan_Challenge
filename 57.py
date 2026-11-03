from math import lcm
class Solution:
    def subarrayLCM(self, nums, k):
        count = 0

        for i in range(len(nums)):
            curr = 1

            for j in range(i, len(nums)):
                curr = lcm(curr, nums[j])

                if curr == k:
                    count += 1
                elif curr > k:
                    break

        return count