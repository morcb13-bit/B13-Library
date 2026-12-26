#!/usr/bin/env python3
"""
b13_quickstart.py ― 最初に走らせる一本 / run this first
B13-Library の code/ に置いて走らせる。
"""
from b13_repl import answer, self_test

EXAMPLES = [(289, None, None), (2026, "+", -1000), (2026, "*", 13),
            (2026, "/", 7), (2026, "/", -7), (-100, "/", 8)]

if __name__ == "__main__":
    for a, op, b in EXAMPLES:
        lines, ok = answer(a, op, b)
        print(f"[{a}]" if op is None else f"[{a} {op} {b}]")
        for line in lines:
            print("  " + line)
        print("  " + ("OK" if ok else "NG"))
    print()
    self_test()
