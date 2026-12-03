def read_in():

    N, V = list(map(int, input().split()))
    vs, ws = [], []
    for _ in range(N):
        v, w = list(map(int, input().split()))
        vs.append(v)
        ws.append(w)

    return vs, ws, N, V


def solve(vs: list, ws: list, N: int, V: int):
    # dp = [[0] * (V + 1) for _ in range(N + 1)]  # 前i个，剩余容量rest_v,最大价值

    # for i in range(1, N + 1):
    #     for rest_v in range(1, V + 1):
    #         if rest_v - vs[i - 1] >= 0:
    #             dp[i][rest_v] = max(
    #                 dp[i - 1][rest_v - vs[i - 1]] + ws[i - 1], dp[i - 1][rest_v]
    #             )
    #         else:
    #             dp[i][rest_v] = dp[i - 1][rest_v]
    # print(dp[-1][-1])

    dp = [0] * (V + 1)  # 前i个，剩余容量rest_v,最大价值

    for i in range(N, 0, -1):
        for rest_v in range(V, 0, -1):
            if rest_v - vs[i - 1] >= 0:
                dp[rest_v] = max(dp[rest_v - vs[i - 1]] + ws[i - 1], dp[rest_v])
            else:
                dp[rest_v] = dp[rest_v]
    print(dp[-1])


solve(*read_in())
