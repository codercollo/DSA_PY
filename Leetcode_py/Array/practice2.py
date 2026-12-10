"""

Best Time to Buy and Sell Stock

You are given an array of prices where prices[i] is the price of a
given stock on an ith day.
You want to maximize your profit by choosing a single day to buy
one stock and choosing a different day in the future to sell that
stock.
Return the maximum profit you can achieve from this transaction.
If you cannot achieve any profit, return 0
Input: prices = [7,1,5,3,6,4]
Output: 5
Explanation: Buy on day 2 (price = 1) and sell on day 5 (price = 6),
profit = 6-1 = 5.

"""

"""

Complexity & Data Structure

• Data Structure Used: Primitive variables (min_price and max_profit) — no auxiliary data structure like a hash table or extra array is needed.
• Time Complexity: O(N) — You scan the prices array once, doing constant O(1) comparisons on each day.
• Space Complexity: O(1) — Only two integer variables are stored in memory regardless of how large the prices array gets.

To solve Best Time to Buy and Sell Stock efficiently, use a one-pass greedy
approach (or two pointer sliding window) to track the lowest  buying price
seen so far thus O(N) time and O(1) space

"""


def maxProfit(prices: list[int]) -> int:
    # Track the lowest price seen so far and the highest profit achievable
    min_price = float("inf")
    max_profit = 0

    for price in prices:
        # Found a cheaper day to buy
        if price < min_price:
            min_price = price

        # Check if selling today beats our best profit so far
        elif price - min_price > max_profit:
            max_profit = price - min_price

    return max_profit


prices = [7, 1, 5, 3, 6, 4]
print(maxProfit(prices))
