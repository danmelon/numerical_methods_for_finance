## T3

K = 100
'''
def call_payoff(S, K):
        if S > K:
            return S-K
        else:
            return 0

def put_payoff(S, K):
        if S < K:
            return K-S
        else:
            return 0



print(f"{'Stock Price':>5}{'Call Payoff':>12}{'Put Payoff':>14}")


for S in range(80, 121, 10):
    print(f"{S:>12}{call_payoff(S, K):>12.2f}{put_payoff(S, K):>12.2f}")

'''

## T3 V2:

'''

def call_payoff(S, K):
    return max(S-K, 0)

def put_payoff(S, K):
    return max(K-S, 0)


print(f"{'Stock Price':>5}{'Call Payoff':>12}{'Put Payoff':>14}")


for S in range(80, 121, 10):
    print(f"{S:>12}{call_payoff(S, K):>12.2f}{put_payoff(S, K):>12.2f}")

'''

## T3 Stretch

def call_payoff(S, K):
    return max(S-K, 0)

def put_payoff(S, K):
    return max(K-S, 0)

def straddle(S, K):
    return call_payoff(S,K) + put_payoff(S,K)


print(f"{'Stock Price':>12}{'Call Payoff':>14}{'Put Payoff':>14}{'Straddle Payoff':>17}")


for S in range(80, 121, 10):
    print(f"{S:>12}{call_payoff(S, K):>14.2f}{put_payoff(S, K):>14.2f}{straddle(S, K):>17.2f}")


