def tribonnacci(n):
    # Base case
    if n == 0:
        return 0
    elif n == 1:
        return 0
    elif n == 2:
        return 1
    else:
        return tribonnacci(n - 1) + tribonnacci(n - 2) + tribonnacci(n - 3)

print([tribonnacci(i) for i in range(10)])


def fibonacci_dp(n):
    if n == 0:
        return 0
    dp = [0, 1]
    for _ in range(2, n+1):
        dp.append(dp[-1]+ dp[-2])
    return dp[n]

def tribonacci_dp(n):
    if n == 0:
        return 0
    if n == 1:
        return 0
    dp = [0, 0, 1]
    for _ in range(3, n+1):
        dp.append(dp[-1] + dp[-2] + dp[-3])
    return dp[n]