"""Futoshiki Blitz solver.

Queue-driven bitmask propagation: each cell holds a mask of the
values still possible there. A singleton cell removes its value
from every row/column peer; an inequality a < b trims a below b's
largest possible value and b above a's smallest. When the queue
drains, a hidden-single sweep over every row and column assigns
any value that fits in only one cell, then propagation resumes.
When both stall, branch on the cell with the fewest candidates
(MRV), copying the mask list. Reads the batch from the only file in
MAKEFUN_INPUT_DIR (fallback /input) and writes the solved grids
to the matching file in MAKEFUN_OUTPUT_DIR (fallback /output).
"""

import os
import sys

sys.setrecursionlimit(10000)

_PEERS = {}
_UNITS = {}


def peers_for(n):
    peers = _PEERS.get(n)
    if peers is None:
        peers = []
        for r in range(n):
            for c in range(n):
                ps = [r * n + cc for cc in range(n) if cc != c]
                ps += [rr * n + c for rr in range(n) if rr != r]
                peers.append(ps)
        _PEERS[n] = peers
    return peers


def units_for(n):
    units = _UNITS.get(n)
    if units is None:
        units = [[r * n + c for c in range(n)] for r in range(n)]
        units += [[r * n + c for r in range(n)] for c in range(n)]
        _UNITS[n] = units
    return units


def propagate(masks, peers, greater, smaller, queue, units, n):
    inqueue = bytearray(len(masks))
    while True:
        for i in queue:
            inqueue[i] = 1
        if not _drain(masks, peers, greater, smaller, queue, inqueue):
            return False
        # Hidden singles: a value that fits in one cell of a row or
        # column belongs there. This prunes far more search than it
        # costs on minimal-clue grids.
        changed = []
        for unit in units:
            for v in range(n):
                bit = 1 << v
                count = 0
                last = -1
                for i in unit:
                    if masks[i] & bit:
                        count += 1
                        last = i
                        if count > 1:
                            break
                if count == 0:
                    return False
                if count == 1 and masks[last] != bit:
                    masks[last] = bit
                    changed.append(last)
        if not changed:
            return True
        queue = changed


def _drain(masks, peers, greater, smaller, queue, inqueue):
    while queue:
        i = queue.pop()
        inqueue[i] = 0
        mi = masks[i]
        if mi == 0:
            return False
        if mi & (mi - 1) == 0:
            for p in peers[i]:
                if masks[p] & mi:
                    masks[p] &= ~mi
                    if masks[p] == 0:
                        return False
                    if not inqueue[p]:
                        inqueue[p] = 1
                        queue.append(p)
        # i < g: g must exceed i's smallest possible value.
        low = (mi & -mi).bit_length()  # smallest value in mi
        keep = ~((1 << low) - 1)
        for g in greater[i]:
            new = masks[g] & keep
            if new != masks[g]:
                if new == 0:
                    return False
                masks[g] = new
                if not inqueue[g]:
                    inqueue[g] = 1
                    queue.append(g)
        # s < i: s must stay below i's largest possible value.
        high = mi.bit_length()  # largest value in mi
        keep = (1 << (high - 1)) - 1
        for s in smaller[i]:
            new = masks[s] & keep
            if new != masks[s]:
                if new == 0:
                    return False
                masks[s] = new
                if not inqueue[s]:
                    inqueue[s] = 1
                    queue.append(s)
    return True


def solve(masks, peers, greater, smaller, units, n):
    # Pick the open cell with the fewest candidates.
    best = -1
    best_count = 99
    for i, m in enumerate(masks):
        c = m.bit_count()
        if 1 < c < best_count:
            best = i
            best_count = c
            if c == 2:
                break
    if best < 0:
        return masks
    m = masks[best]
    while m:
        bit = m & -m
        m ^= bit
        trial = masks[:]
        trial[best] = bit
        if propagate(trial, peers, greater, smaller, [best], units, n):
            solved = solve(trial, peers, greater, smaller, units, n)
            if solved is not None:
                return solved
    return None


def solve_puzzle(n, grid, ineqs):
    full = (1 << n) - 1
    masks = [1 << (v - 1) if v else full for v in grid]
    greater = [[] for _ in range(n * n)]
    smaller = [[] for _ in range(n * n)]
    for a, b in ineqs:
        greater[a].append(b)
        smaller[b].append(a)
    peers = peers_for(n)
    units = units_for(n)
    if not propagate(masks, peers, greater, smaller, list(range(n * n)), units, n):
        raise ValueError("unsatisfiable puzzle")
    solved = solve(masks, peers, greater, smaller, units, n)
    if solved is None:
        raise ValueError("unsatisfiable puzzle")
    return [m.bit_length() for m in solved]


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = sorted(os.listdir(in_dir))
    name = names[0]
    with open(os.path.join(in_dir, name), "rb") as fh:
        nums = list(map(int, fh.read().split()))
    pos = 0
    t = nums[pos]
    pos += 1
    out_lines = []
    for _ in range(t):
        n = nums[pos]
        k = nums[pos + 1]
        pos += 2
        grid = nums[pos:pos + n * n]
        pos += n * n
        ineqs = []
        for _ in range(k):
            r1, c1, r2, c2 = nums[pos:pos + 4]
            pos += 4
            ineqs.append((r1 * n + c1, r2 * n + c2))
        solved = solve_puzzle(n, grid, ineqs)
        for r in range(n):
            out_lines.append(" ".join(map(str, solved[r * n:(r + 1) * n])))
    os.makedirs(out_dir, exist_ok=True)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "w") as fh:
        fh.write("\n".join(out_lines) + "\n")


if __name__ == "__main__":
    main()
