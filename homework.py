# 1.1
n = int(input())
dp = [0] * (n + 1)
for i in range(2, n + 1):
    best = dp[i - 1] + 1
    if i % 2 == 0 and dp[i // 2] + 1 < best:
        best = dp[i // 2] + 1
    if i % 3 == 0 and dp[i // 3] + 1 < best:
        best = dp[i // 3] + 1
    dp[i] = best
print(dp[n])

# 1. 2
n = int(input())
coins = list(map(int, input().split()))
S = int(input())

INF = float('inf')
dp = [0] + [INF] * S

for x in coins:
    for s in range(x, S + 1):
        if dp[s - x] + 1 < dp[s]:
            dp[s] = dp[s - x] + 1

if dp[S] == INF:
    print(-1)
else:
    print(dp[S])

# 2.1
def get_country_name(phone_number):
    if type(phone_number) != str:
        raise TypeError("Phone number must be a string")

    if phone_number.startswith("+34"):
        country = "Spain"
    elif phone_number.startswith("+66"):
        country = "Thailand"
    else:
        raise LookupError("No country code found")

    if len(phone_number) != 13:
        raise ValueError("Wrong number of characters")

    return country

#2 .2
def get_country_name(phone_number):
    assert type(phone_number) == str, "Phone number must be a string"
    assert phone_number.startswith("+34") or phone_number.startswith("+66"), "Number must start with a country code (+34 or +66)"

    number = phone_number[3:]
    assert len(number) == 10, "Number after the country code must have exactly 10 digits"
    assert number.isdigit(), "Number after the country code must contain only digits"

    if phone_number.startswith("+34"):
        return "Spain"
    else:
        return "Thailand"