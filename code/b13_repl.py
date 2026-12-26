#!/usr/bin/env python3
"""
b13_repl.py ― 平衡13進の対話電卓 / interactive balanced base-13 calculator
========================================================================
B13-Library の code/ に置いて走らせる。計算は b13_balanced.py と b13_arith.py の
add / neg / mul / divide をそのまま使う。外部ライブラリは要らない。

  python3 b13_repl.py           対話
  python3 b13_repl.py --test    自己検定（合格 0、不合格 1 で終わる）

検算は二つ。どちらも「表示した桁」から計算し直す。
  1. 桁のまま：割り算は 商×割る数＋余り が元の桁の列に戻るか
  2. 観察者側の読み：桁を10進に戻した値が、Python の整数計算と合うか
"""
from __future__ import annotations
import re
import sys
from b13_balanced import add, neg, sub, sign, from_decimal, to_int, show
from b13_arith import mul, divide

N = 13
H = 6
PATTERN = re.compile(r"^([+-]?[0-9]+)(?:\s*([-+*/x×÷−])\s*([+-]?[0-9]+))?$")
SAME = {"x": "*", "×": "*", "÷": "/", "−": "-"}


def read(text):
    """'2026 / 7' → (2026, '/', 7)。一つの数だけなら (2026, None, None)。"""
    m = PATTERN.match(text.strip().replace("−", "-"))
    if not m:
        raise ValueError(text)
    a, op, b = m.groups()
    return int(a), SAME.get(op, op), None if b is None else int(b)


def digits(n):
    return from_decimal(str(n), N)


def in_range(*rows):
    return all(-H <= d <= H for row in rows for d in row)


def check_div(a, b, q, r):
    """a, b は入力の整数。q, r は表示する桁の列。桁から計算し直して判定する。"""
    A, B = digits(a), digits(b)
    back = add(mul(q, B, N)[0], r, N)
    rr = add(r, r, N)
    size_b = B if sign(B) > 0 else neg(B)
    size_rr = rr if sign(rr) >= 0 else neg(rr)
    return (in_range(q, r)
            and back == A                                   # 桁のまま戻るか
            and sign(sub(size_b, size_rr, N)) >= 0          # |余り| は |割る数| の半分以内か
            and to_int(q, N) * b + to_int(r, N) == a)       # 観察者側の読み


def check_value(n, row):
    return in_range(row) and to_int(row, N) == n


def answer(a, op, b):
    """(表示する行, 検算の合否) を返す。"""
    A = digits(a)
    if op is None:
        return [f"{a} = {show(A, N)}"], check_value(a, A)
    B = digits(b)
    if op == "/":
        q, r, _ = divide(A, B, N)
        ok = check_div(a, b, q, r)
        return [f"商   / quotient  : {show(q, N)} = {to_int(q, N)}",
                f"余り / remainder : {show(r, N)} = {to_int(r, N)}",
                f"検算 / check     : {to_int(q, N)} × ({b}) + ({to_int(r, N)}) = "
                f"{to_int(q, N) * b + to_int(r, N)}"], ok
    if op == "+":
        c, true = add(A, B, N), a + b
    elif op == "-":
        c, true = sub(A, B, N), a - b
    else:
        c, true = mul(A, B, N)[0], a * b
    return [f"答え / answer    : {show(c, N)} = {to_int(c, N)}"], check_value(true, c)


def self_test():
    """正しい答えが全部 OK になり、桁を一つ壊した答えが全部 NG になるか。"""
    good = bad = tried_good = tried_bad = 0
    for a in range(-60, 61):
        for b in range(-15, 16):
            for op in "+-*/":
                if op == "/" and b == 0:
                    continue
                tried_good += 1
                good += answer(a, op, b)[1]
            if b != 0:
                q, r, _ = divide(digits(a), digits(b), N)
                for row in (0, 1):
                    broken = [list(q), list(r)]
                    broken[row][0] += 1 if broken[row][0] < H else -1
                    tried_bad += 1
                    bad += not check_div(a, b, *broken)
    # 2026 ÷ 7 の商を (1,2,−1,−1)₁₃ と書き違えた例
    tried_bad += 1
    bad += not check_div(2026, 7, [-1, -1, 2, 1], [3])
    print(f"正しい答えが OK / correct accepted : {good} / {tried_good}")
    print(f"壊した答えが NG / broken rejected  : {bad} / {tried_bad}")
    ok = good == tried_good and bad == tried_bad
    print("合格 / PASS" if ok else "不合格 / FAIL")
    return ok


def main():
    print("B13 REPL ― 平衡13進 / balanced base 13（桁 −6…+6）")
    print("例 / e.g.  2026 / 7    2026 * 13    -89 + 144    289      終わり / quit: q")
    while True:
        try:
            text = input("b13> ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            return
        if text.lower() in ("q", "quit", "exit"):
            return
        if not text:
            continue
        try:
            a, op, b = read(text)
        except ValueError:
            print("読めません。整数で書いてください / integers only, e.g. 2026 / 7")
            continue
        if op == "/" and b == 0:
            print("0 では割れません / division by zero")
            continue
        lines, ok = answer(a, op, b)
        for line in lines:
            print(line)
        print("OK" if ok else "NG ― この答えは使わないでください / do not use this result")


if __name__ == "__main__":
    if "--test" in sys.argv[1:]:
        sys.exit(0 if self_test() else 1)
    main()
