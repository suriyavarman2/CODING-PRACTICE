def max_profit(prices):
    min_price = prices[0]
    max_profit = 0
    for price in prices:
        min_price = min(min_price, price)
        max_profit = max(max_profit, price - min_price)
    return max_profit

if __name__ == "__main__":
    n = int(input().strip())
    prices = list(map(int, input().strip().split()))
    print(max_profit(prices))
