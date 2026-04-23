import numpy as np

def calculate_banzhaf_dp(weights, quota):
    n = len(weights)
    names = list(weights.keys())
    w = list(weights.values())
    total_power = []
    for i in range(n):
        other_weights = w[:i] + w[i+1:]
        max_w = sum(other_weights)
        dp = [0] * (max_w + 1)
        dp[0] = 1
        for weight in other_weights:
            for j in range(max_w, weight - 1, -1):
                dp[j] += dp[j - weight]
        critical_count = 0
        for j in range(max(0, quota - w[i]), min(max_w + 1, quota)):
            critical_count += dp[j]
        total_power.append(critical_count)
    total = sum(total_power)
    return {names[i]: (total_power[i] / total if total > 0 else 0) for i in range(n)}