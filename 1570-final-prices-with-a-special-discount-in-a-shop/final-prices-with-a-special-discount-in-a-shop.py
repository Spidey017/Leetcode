class Solution:
    def finalPrices(self, prices: list[int]) -> list[int]:
        result = []

        for i in range(len(prices)):
            j = i + 1

            while j < len(prices) and prices[j] > prices[i]:
                j += 1

            if j < len(prices):
                result.append(prices[i] - prices[j])
            else:
                result.append(prices[i])

        return result