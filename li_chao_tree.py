#!/usr/bin/env python3
"""Li Chao tree — dynamic convex hull trick for min-line queries."""

class Line:
    __slots__ = ("m", "b")
    def __init__(self, m, b): self.m = m; self.b = b
    def eval(self, x): return self.m * x + self.b

class LiChaoTree:
    def __init__(self, lo, hi):
        self.lo, self.hi = lo, hi
        self.line = None; self.left = self.right = None
    def add(self, new):
        lo, hi = self.lo, self.hi; mid = (lo+hi)//2
        if not self.line: self.line = new; return
        left_better = new.eval(lo) < self.line.eval(lo)
        mid_better = new.eval(mid) < self.line.eval(mid)
        if mid_better: self.line, new = new, self.line; left_better = not left_better
        if lo == hi: return
        if left_better:
            if not self.left: self.left = LiChaoTree(lo, mid)
            self.left.add(new)
        else:
            if not self.right: self.right = LiChaoTree(mid+1, hi)
            self.right.add(new)
    def query(self, x):
        lo, hi = self.lo, self.hi; mid = (lo+hi)//2
        res = self.line.eval(x) if self.line else float('inf')
        if lo == hi: return res
        if x <= mid and self.left: res = min(res, self.left.query(x))
        elif x > mid and self.right: res = min(res, self.right.query(x))
        return res

def main():
    t = LiChaoTree(-100, 100)
    t.add(Line(1, 0)); t.add(Line(-1, 5)); t.add(Line(0, 2))
    for x in [-5, 0, 3, 10]:
        print(f"min at x={x}: {t.query(x)}")

if __name__ == "__main__": main()
