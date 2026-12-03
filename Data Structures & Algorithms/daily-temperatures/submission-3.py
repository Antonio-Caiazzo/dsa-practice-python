class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:

        n = len(temperatures)
        result = [0] * n

        for i in range(n - 2, -1, -1):

            j = i + 1

            while True:

                if temperatures[j] > temperatures[i]:
                  result[i] = j - i
                  break
                elif temperatures[j] <= temperatures[i] and result[j] == 0:
                  break
                elif temperatures[j] <= temperatures[i]:
                  j += result[j]

        return result