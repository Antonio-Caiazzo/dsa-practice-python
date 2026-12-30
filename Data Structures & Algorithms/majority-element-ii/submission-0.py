class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:

        candidate_1 = None
        count_1 = 0
        candidate_2 = None
        count_2 = 0

        for num in nums:

            if candidate_1 == num:
                count_1 += 1

            elif candidate_2 == num:
                count_2 += 1

            elif count_1 == 0:
                candidate_1 = num
                count_1 += 1

            elif count_2 == 0:
                candidate_2 = num
                count_2 += 1

            else:
                count_1 -= 1
                count_2 -= 1

        result = []
        limit = len(nums) // 3

        count_1 = 0
        count_2 = 0

        for num in nums:

            if num == candidate_1:
                count_1 += 1
            elif num == candidate_2:
                count_2 += 1

        if count_1 > limit:
            result.append(candidate_1)
        if count_2 > limit:
            result.append(candidate_2)

        return result
