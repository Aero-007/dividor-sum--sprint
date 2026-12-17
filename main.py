import os
import sys
from math import gcd

# Deterministic Miller-Rabin bases for n < 2^64.
_BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)
_SMALL = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)


def is_prime(n):
    for p in _SMALL:
        if n % p == 0:
            return n == p
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    for a in _BASES:
        a %= n
        if a == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def _pollard(n):
    """Brent's Pollard rho; n composite, not divisible by small primes."""
    if n % 2 == 0:
        return 2
    c = 1
    while True:
        y = 2
        r = 1
        q = 1
        g = 1
        m = 256
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                lim = m if m < r - k else r - k
                for _ in range(lim):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                k += m
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
        if g != n:
            return g
        c += 1


def _factor(n, out):
    if n == 1:
        return
    if is_prime(n):
        out.append(n)
        return
    d = _pollard(n)
    _factor(d, out)
    _factor(n // d, out)


def sigma(n):
    """Sum of all positive divisors of n (2 <= n < 2^62)."""
    result = 1
    # Strip small factors first; cheap and handles smooth numbers.
    for p in _SMALL:
        if n % p == 0:
            term = 1
            power = 1
            while n % p == 0:
                n //= p
                power *= p
                term += power
            result *= term
            if n == 1:
                return result
    factors = []
    _factor(n, factors)
    factors.sort()
    i = 0
    while i < len(factors):
        p = factors[i]
        term = 1
        power = 1
        while i < len(factors) and factors[i] == p:
            power *= p
            term += power
            i += 1
        result *= term
    return result


def solve(data):
    if not data:
        return b""
    n = int(data[0])
    cache = {}
    lines = []
    for tok in data[1:1 + n]:
        x = int(tok)
        v = cache.get(x)
        if v is None:
            v = sigma(x)
            cache[x] = v
        lines.append(str(v))
    return ("\n".join(lines) + "\n").encode() if lines else b""


def main():
    # Grader: stdin closed; input is the only .in file in MAKEFUN_INPUT_DIR
    # (fallback /input), answers go to the same-named .out in
    # MAKEFUN_OUTPUT_DIR (fallback /output).
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        names = [f for f in os.listdir(in_dir) if f.endswith(".in")]
    except OSError:
        names = []
    if names:
        name = names[0]
        with open(os.path.join(in_dir, name), "rb") as f:
            data = f.read().split()
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, name[:-3] + ".out"), "wb") as f:
            f.write(solve(data))
    else:
        # Local fallback only; the grader never takes this path.
        sys.stdout.buffer.write(solve(sys.stdin.buffer.read().split()))


if __name__ == "__main__":
    main()
