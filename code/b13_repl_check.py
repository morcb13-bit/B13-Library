#!/usr/bin/env python3
"""
b13_repl_check.py ― 記事の数を出し直す / reproduces the numbers in the article
==============================================================================
走らせる前に決めた基準：
  1. 割り算   すべての組で 商×b＋余り = a、2|余り| ≤ |b|、桁が −6…+6 → 合格
              商を一つずらした答えは、2|余り| ≤ |b| を破るか、ちょうど真ん中（2|余り| = |b|）→ 合格
  2. 検算     桁を一つ壊した答えを全部 NG にすれば合格。一つでも OK にしたら不合格
              負の対照：桁を見ない検算は、同じ壊した答えに NG を返せないはず
  3. 足す回数 商の桁の絶対値の和と一致すれば合格。0〜12 の13進の桁の和と比べる
"""
from b13_balanced import from_decimal, to_int, show
from b13_arith import divide
from b13_repl import check_div

N, H = 13, 6


def run(a, b):
    q, r, adds = divide(from_decimal(str(a), N), from_decimal(str(b), N), N)
    return q, r, adds


def ok_def(a, b, q, r):
    Q, R = to_int(q, N), to_int(r, N)
    return Q * b + R == a and 2 * abs(R) <= abs(b) and all(-H <= d <= H for d in q + r)


def plain_sum(n):
    """0〜12 の13進で書いたときの桁の和（＝桁の数だけ足す場合の回数）。"""
    n, s = abs(n), 0
    while n:
        s += n % 13
        n //= 13
    return s


def pairs():
    small = [(a, b) for a in range(-400, 401) for b in range(-40, 41) if b]
    f = [1, 2]
    while len(f) < 160:
        f.append(f[-1] + f[-2])
    big = [(s * f[i], f[j]) for i in range(20, 160, 3) for j in range(5, 80, 5) if j < i for s in (1, -1)]
    return small, big, f


def main():
    small, big, f = pairs()
    print("1. 割り算 / division")
    allok = True
    for name, ps in (("小さい数 −400…400 ÷ −40…40", small), (f"フィボナッチ数（最大 {len(str(f[158]))} 桁）", big)):
        good = tie = near = 0
        for a, b in ps:
            q, r, _ = run(a, b)
            good += ok_def(a, b, q, r)
            R = to_int(r, N)
            tie += 2 * abs(R) == abs(b)
            near += all(2 * abs(R + s * b) >= abs(b) for s in (1, -1))
        allok &= good == near == len(ps)
        print(f"   {name}：合格 {good} / {len(ps)}   一番近い {near} / {len(ps)}   ちょうど真ん中 {tie}")

    print("2. 検算 / check")
    broken = seen = unseen = 0
    for a in range(-60, 61):
        for b in range(-15, 16):
            if not b:
                continue
            q, r, _ = run(a, b)
            Q, R = to_int(q, N), to_int(r, N)
            for row in (0, 1):
                for i in range(len((q, r)[row])):
                    for d in range(-H, H + 1):
                        if d == (q, r)[row][i]:
                            continue
                        x = [list(q), list(r)]
                        x[row][i] = d
                        broken += 1
                        seen += not check_div(a, b, *x)
                        unseen += not (Q * b + R == a)       # 桁を見ない検算
    allok &= seen == broken and unseen == 0
    print(f"   壊した答え {broken}   桁から計算し直す検算の NG {seen}   桁を見ない検算の NG {unseen}")

    print("3. 足す回数 / additions")
    same = bal = pla = 0
    for a, b in big:
        q, _, adds = run(a, b)
        same += adds == sum(abs(d) for d in q)
        bal += adds
        pla += plain_sum(to_int(q, N))
    allok &= same == len(big)
    print(f"   商の桁の絶対値の和と一致 {same} / {len(big)}   平衡13進 {bal} 回   0〜12 の13進 {pla} 回")
    print("合格 / PASS" if allok else "不合格 / FAIL")
    print()
    print("例 / examples（Python の divmod と並べる）")
    for a, b in ((2026, 7), (2026, -7), (2, -7), (-100, 8), (100, 8), (2026, 13)):
        q, r, n = run(a, b)
        print(f"   {a} ÷ {b}：{show(q, N)} = {to_int(q, N)} 余り {to_int(r, N)}（{n} 回）   divmod {divmod(a, b)}")
    log = []
    divide(from_decimal("2026", N), from_decimal("7", N), N, log)
    print("  ", log)


if __name__ == "__main__":
    main()
