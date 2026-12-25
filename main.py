import sys


def edit_distance(a, b):
    """Exact Levenshtein distance via Myers' bit-vector algorithm.

    The shorter string becomes the bit pattern, so every step is a handful
    of arbitrary-precision integer operations (run in C) over at most
    600 bits, instead of a Python-level dynamic-programming table.
    """
    if a == b:
        return 0
    if len(a) > len(b):
        a, b = b, a
    m = len(a)
    if m == 0:
        return len(b)
    masks = {}
    for i, ch in enumerate(a):
        masks[ch] = masks.get(ch, 0) | (1 << i)
    full = (1 << m) - 1
    top = 1 << (m - 1)
    pv = full
    mv = 0
    score = m
    get = masks.get
    for ch in b:
        eq = get(ch, 0)
        xv = eq | mv
        xh = (((eq & pv) + pv) ^ pv) | eq
        ph = mv | ~(xh | pv)
        mh = pv & xh
        if ph & top:
            score += 1
        if mh & top:
            score -= 1
        ph = ((ph << 1) | 1) & full
        mh = (mh << 1) & full
        pv = (mh | ~(xv | ph)) & full
        mv = ph & xv
    return score


def main():
    lines = sys.stdin.read().split()
    if not lines:
        return
    t = int(lines[0])
    words = lines[1:]
    out = []
    for i in range(t):
        a = words[2 * i]
        b = words[2 * i + 1]
        out.append(str(edit_distance(a, b)))
    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
