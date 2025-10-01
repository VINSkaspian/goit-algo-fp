
def dynamic_programming(items: dict, budget: int) -> list[str]:
    names = list(items.keys())
    costs = [items[n]['cost'] for n in names]
    cals  = [items[n]['calories'] for n in names]
    n = len(names)
    dp = [[0]*(budget+1) for _ in range(n+1)]
    for i in range(1, n+1):
        for w in range(budget+1):
            dp[i][w] = dp[i-1][w]
            if costs[i-1] <= w:
                dp[i][w] = max(dp[i][w], dp[i-1][w-costs[i-1]] + cals[i-1])
    res, w = [], budget
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i-1][w]:
            res.append(names[i-1]); w -= costs[i-1]
    return list(reversed(res))
