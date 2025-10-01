from math import inf, isinf

def data_input():
    df = {
        "stages": [
            ["1"],                   # Stage 1
            ["2", "3", "4", "5"],    # Stage 2
            ["6", "7", "8"],         # Stage 3
            ["9", "10", "11"],       # Stage 4
            ["12"]                   # Stage 5 (terminal)
        ],
        "edges": {
            # stage 1
            ("1", "2"): 8, ("1", "3"): 7, ("1", "4"): 3, ("1", "5"): 2,
            # stage 2
            ("2", "6"): 4, ("2", "7"): 2, ("2", "8"): 1, ("3", "6"): 2, ("3", "7"): 7, ("4", "8"): 11, ("5", "7"): 11, ("5", "8"): 8,
            # stage 3
            ("6", "9"): 6, ("6", "10"): 5, ("7", "9"): 4, ("7", "10"): 3, ("8", "10"): 5, ("8", "11"): 6,
            # stage 4
            ("9", "12"): 4, ("10", "12"): 2, ("11", "12"): 5,
        },
        "start": "1",
        "terminals": {"12"}
    }
    return df

def build_dp_table(df):
    stages, edges, terminals = df["stages"], df["edges"], df["terminals"]

    nodes = []
    for layer in stages:
        for u in layer:
            nodes.append(u)
    value = {}
    for u in nodes: value[u] = float("inf") # value 초기값 : 무한대
    policy = {}
    for u in nodes: policy[u] = None # policy : 다음에 갈 최적의 노드, 초기값 : None

    # 터미널 노드 초기화
    for t in terminals:
        value[t] = 0.0

    # DP 실행(뒤에서 앞으로)
    for k in range(len(stages) - 2, -1, -1):   # [-1] ~ [0] 역방향으로
        for u in stages[k]:
            best_cost = float("inf")
            best_next = None
            for v in stages[k + 1]:
                if (u, v) in edges:  # 간선이 있을 때만
                    cand = edges[(u, v)] + value[v] # 후보 비용을 계산하여
                    if cand < best_cost: # best_cost를 갱신
                        best_cost = cand
                        best_next = v
            value[u] = best_cost # value, policy 값 갱신
            policy[u] = best_next

    return value, policy # table

def build_path(policy, start):
    path, u, seen = [start], start, {start}
    while policy.get(u) is not None:
        u = policy[u]
        if u in seen: break
        seen.add(u)
        path.append(u)
    return path

def main():
    df = data_input()
    value, policy = build_dp_table(df)

    print("== DP Table ==")
    for k, layer in enumerate(df["stages"]):
        print(f"[Stage {k}]")
        for u in layer:
            v = value[u]
            print(f"  {u:>3} | Value: {('INF' if isinf(v) else v)} | Next: {policy[u]}")
    print("\nOptimal path:", " -> ".join(build_path(policy, df["start"])))

if __name__ == "__main__":
    main()