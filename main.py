"""Exact 0/1 knapsack solver (Akun 4, Joy Boy Office).

Reads one batch from /input/<id>.in and writes one answer per case to
/output/<id>.out.  Standard input is closed and standard output is not
read by the grader, so the file paths are the interface; when /input
does not exist (local runs) it falls back to stdin/stdout.

Per case the solver picks, from the case's own numbers, the cheapest
exact method that is guaranteed fast:

* everything fits -> total value;
* DP over capacity when n * W is small (list-comprehension updates,
  so the inner loop runs at C speed);
* DP over value when n * total value is small;
* meet-in-the-middle when n <= 30 and both DPs would be big.

Items of value 0 never help and items heavier than W never fit, so
both are dropped before solving.
"""

import os
import sys
from bisect import bisect_right

INF = 10 ** 19


def _dp_capacity(items, W):
    dp = [0] * (W + 1)
    for w, v in items:
        dp[w:] = [x if x >= y + v else y + v
                  for x, y in zip(dp[w:], dp)]
    return dp[W]


def _dp_value(items, W, total_v):
    dp = [INF] * (total_v + 1)
    dp[0] = 0
    for w, v in items:
        dp[v:] = [x if x <= y + w else y + w
                  for x, y in zip(dp[v:], dp)]
    ans = total_v
    while dp[ans] > W:
        ans -= 1
    return ans


def _frontier(part, W):
    subs = [(0, 0)]
    for w, v in part:
        subs += [(sw + w, sv + v) for sw, sv in subs if sw + w <= W]
    subs.sort()
    out = []
    best = -1
    for w, v in subs:
        if v > best:
            out.append((w, v))
            best = v
    return out


def _meet_in_the_middle(items, W):
    half = len(items) // 2
    left = _frontier(items[:half], W)
    right = _frontier(items[half:], W)
    rw = [w for w, _ in right]
    rv = [v for _, v in right]
    best = 0
    for w, v in left:
        i = bisect_right(rw, W - w) - 1
        if i >= 0 and v + rv[i] > best:
            best = v + rv[i]
    return best


def solve_case(items, W):
    if W <= 0 or not items:
        return 0
    total_w = 0
    total_v = 0
    for w, v in items:
        total_w += w
        total_v += v
    if total_w <= W:
        return total_v
    # NOTE: no dominance filter here. Dropping an item that another
    # item beats on both weight and value is unsound for 0/1 knapsack:
    # the beating item can already sit in the same optimal set, so the
    # beaten item may still belong in the optimum.
    n = len(items)
    cap_cost = n * (W + 1)
    val_cost = n * (total_v + 1)
    if n <= 30 and min(cap_cost, val_cost) > 2000000:
        return _meet_in_the_middle(items, W)
    if cap_cost <= val_cost:
        return _dp_capacity(items, W)
    return _dp_value(items, W, total_v)


def solve_all(data):
    nums = list(map(int, data.split()))
    if not nums:
        return []
    t = nums[0]
    pos = 1
    answers = []
    for _ in range(t):
        n, W = nums[pos], nums[pos + 1]
        pos += 2
        items = []
        for _ in range(n):
            w, v = nums[pos], nums[pos + 1]
            pos += 2
            if w <= W and v > 0:
                items.append((w, v))
        answers.append(solve_case(items, W))
    return answers


def main():
    in_dir = "/input"
    if os.path.isdir(in_dir):
        names = sorted(f for f in os.listdir(in_dir) if f.endswith(".in"))
        in_path = os.path.join(in_dir, names[0])
        with open(in_path, "rb") as f:
            data = f.read()
        out_dir = "/output"
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, names[0][:-3] + ".out")
    else:
        data = sys.stdin.buffer.read()
        out_path = None
    answers = solve_all(data)
    text = "\n".join(str(a) for a in answers)
    if text:
        text += "\n"
    if out_path:
        with open(out_path, "w") as f:
            f.write(text)
    else:
        sys.stdout.write(text)


if __name__ == "__main__":
    main()
