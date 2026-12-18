class Solution:
    def arrayRankTransform(self, arr: list[int]) -> list[int]:
        sorted_arr = sorted(set(arr))
        ranks = {}
        result = []

        for i in range(len(sorted_arr)):
            ranks[sorted_arr[i]] = i + 1

        for num in arr:
            result.append(ranks[num])

        return result
        