#!/usr/bin/env python3
"""Batch maze solver for "64-Maze Blitz: Fastest Python Solver Wins".

Reads the batch of mazes from /input/<id>.in (the only file in /input) and
writes the answers to /output/<id>.out. When /input holds no file, reads
the batch from standard input and writes the answers to standard output
(the listing's sample check pipes stdin/stdout).

Input: first line T, then per maze "R C" + R lines of exactly C chars
('.', '#', 'S', 'E'). Answer: T lines, shortest steps S->E (4-dir, no
wrap, no diagonals) or -1. Python 3.13, standard library only.
"""

import os
import sys
from collections import deque

def solve_maze(rows, r, c):
    # Flat grid, one '#' column on the right of every row plus one '#'
    # row above and below, so every neighbour lookup stays in bounds and
    # hits a wall at the edges (no wrap, no row run-together). Layer by
    # layer BFS with a list queue + head index; no (r, c) tuples, no
    # dicts/sets in the hot path.
    w = c + 1
    flat = bytearray(b"#" * ((r + 2) * w))
    for i, row in enumerate(rows):
        flat[(i + 1) * w:(i + 1) * w + c] = row
    s = flat.find(83)  # 'S'
    e = flat.find(69)  # 'E'
    dist = [-1] * ((r + 2) * w)
    dist[s] = 0
    q = [s]
    head = 0
    fl = flat
    di = dist
    while head < len(q):
        cur = q[head]
        head += 1
        d = di[cur] + 1
        nb = cur - 1
        if fl[nb] != 35 and di[nb] < 0:
            if nb == e:
                return d
            di[nb] = d
            q.append(nb)
        nb = cur + 1
        if fl[nb] != 35 and di[nb] < 0:
            if nb == e:
                return d
            di[nb] = d
            q.append(nb)
        nb = cur - w
        if fl[nb] != 35 and di[nb] < 0:
            if nb == e:
                return d
            di[nb] = d
            q.append(nb)
        nb = cur + w
        if fl[nb] != 35 and di[nb] < 0:
            if nb == e:
                return d
            di[nb] = d
            q.append(nb)
    return -1


def solve_all(data):
    tokens = data.split()
    t = int(tokens[0])
    pos = 1
    out = []
    for _ in range(t):
        r = int(tokens[pos])
        c = int(tokens[pos + 1])
        pos += 2
        rows = tokens[pos:pos + r]
        pos += r
        out.append(str(solve_maze(rows, r, c)))
    return "\n".join(out) + "\n"


def main():
    try:
        names = os.listdir("/input")
    except OSError:
        names = []
    files = [n for n in names if n.endswith(".in")]
    if files:
        name = files[0]
        with open(os.path.join("/input", name), "rb") as f:
            data = f.read()
        os.makedirs("/output", exist_ok=True)
        with open(os.path.join("/output", name[:-3] + ".out"), "wb") as f:
            f.write(solve_all(data).encode())
    else:
        data = sys.stdin.buffer.read()
        sys.stdout.write(solve_all(data))


if __name__ == "__main__":
    main()
