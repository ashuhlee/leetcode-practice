class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        result = []

        def solution(curr, remaining):
            if not remaining:
                result.append(curr)
                return

            for i in range(len(remaining)):
                solution(curr + [remaining[i]], remaining[:i] + remaining[i + 1:])

        solution([], nums)
        return result