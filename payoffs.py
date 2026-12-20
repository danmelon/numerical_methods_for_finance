

K = 100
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