class Solution:
    def max_ice_cream(self, costs: list[int], coins: int) -> int:
        costs.sort()
        total_ice_creams = len(costs)
        count = 0

        for i in range(total_ice_creams):
            if coins >= costs[i]:
                coins = coins - costs[i]
                count += 1

        return count