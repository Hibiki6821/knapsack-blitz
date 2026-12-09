# 0/1 Knapsack Blitz solver (Python 3.13, standard library only).
#
# Reads the batch from /input/<id>.in and writes one answer per case to
# /output/<id>.out. Every case is guaranteed to meet at least one of four
# bounds, and the solver picks a fast exact method per case:
#   - all usable items fit (total weight <= W): answer is their total value
#   - n * W <= 2,000,000: DP over capacities
#   - n * total value <= 2,000,000: DP over values (min weight per value)
#   - otherwise n <= 30: meet in the middle
# An item is usable when its weight is at most W.

import bisect
import os

BOUND = 2_000_000


def dp_cap(items, W):
    # dp[cap] is the best value with total weight at most cap; the full
    # descending range is required so values propagate to higher cells.
    dp = [0] * (W + 1)
    for w, v in items:
        if v <= 0:
            continue
        d = dp
        for cap in range(W, w - 1, -1):
            nv = d[cap - w] + v
            if nv > d[cap]:
                d[cap] = nv
    return dp[W]


def dp_val(items, W, total_v):
    INF = 1 << 62
    dp = [INF] * (total_v + 1)
    dp[0] = 0
    hi = 0
    for w, v in items:
        if v <= 0:
            continue
        hi += v
        d = dp
        for val in range(hi, v - 1, -1):
            nw = d[val - v] + w
            if nw < d[val]:
                d[val] = nw
    for val in range(hi, -1, -1):
        if dp[val] <= W:
            return val
    return 0


def subsets(part):
    res = [(0, 0)]
    for w, v in part:
        res += [(w + dw, v + dv) for dw, dv in res]
    return res


def mitm(items, W):
    h = len(items) // 2
    a_list = subsets(items[:h])
    b_list = subsets(items[h:])
    b_list.sort()
    bw = []
    bv = []
    best = -1
    for w, v in b_list:
        if v > best:
            bw.append(w)
            bv.append(v)
            best = v
    ans = 0
    for w, v in a_list:
        if w > W:
            continue
        i = bisect.bisect_right(bw, W - w) - 1
        if i >= 0:
            nv = v + bv[i]
            if nv > ans:
                ans = nv
    return ans


def solve_case(items, W):
    usable = [(w, v) for w, v in items if w <= W]
    n = len(usable)
    if n == 0:
        return 0
    total_w = 0
    total_v = 0
    for w, v in usable:
        total_w += w
        total_v += v
    if total_w <= W:
        return total_v
    if n * W <= BOUND:
        return dp_cap(usable, W)
    if n * total_v <= BOUND:
        return dp_val(usable, W, total_v)
    return mitm(usable, W)


def main():
    in_dir = os.environ.get("KNAPSACK_IN", "/input")
    out_dir = os.environ.get("KNAPSACK_OUT", "/output")
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        nums = list(map(int, f.read().split()))
    pos = 0
    t = nums[pos]
    pos += 1
    answers = []
    for _ in range(t):
        n = nums[pos]
        W = nums[pos + 1]
        pos += 2
        items = []
        for _ in range(n):
            items.append((nums[pos], nums[pos + 1]))
            pos += 2
        answers.append(str(solve_case(items, W)))
    os.makedirs(out_dir, exist_ok=True)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "w") as f:
        f.write("\n".join(answers) + "\n")


if __name__ == "__main__":
    main()
