"""Divisor Sum Sprint: sigma(X) for up to 128 integers X <= 2^62 - 1.

Reads N and N integers from the task's input file, writes one line per
integer with the sum of its positive divisors.  Pure standard library.
"""

import os
from math import gcd, isqrt

# Deterministic Miller-Rabin bases, proven to decide every n < 2^64.
_MR_BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)


def _sieve(limit):
    flags = bytearray([1]) * (limit + 1)
    flags[0] = flags[1] = 0
    for i in range(2, isqrt(limit) + 1):
        if flags[i]:
            span = i * i
            flags[span::i] = bytearray(len(range(span, limit + 1, i)))
    return [i for i in range(2, limit + 1) if flags[i]]


_SMALL_PRIMES = _sieve(1000)


def _is_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d = n - 1
    s = 0
    while not d & 1:
        d >>= 1
        s += 1
    for a in _MR_BASES:
        a %= n
        if not a:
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


def _rho(n):
    """A non-trivial factor of the composite odd n (Pollard-Brent)."""
    if not n & 1:
        return 2
    c = 1
    while True:
        y = 2
        m = 256
        g = r = q = 1
        ys = y
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = r
            while k and g == 1:
                ys = y
                lim = m if k > m else k
                full = lim >> 2
                for _ in range(full):
                    y = (y * y + c) % n
                    q = q * (x - y)
                    y = (y * y + c) % n
                    q = q * (x - y)
                    y = (y * y + c) % n
                    q = q * (x - y)
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                for _ in range(lim & 3):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                k -= lim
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
    """Append (prime, exponent) pairs of n to out."""
    for p in _SMALL_PRIMES:
        if p * p > n:
            break
        if n % p == 0:
            e = 0
            while n % p == 0:
                n //= p
                e += 1
            out.append((p, e))
    if n == 1:
        return
    if _is_prime(n):
        out.append((n, 1))
        return
    r = isqrt(n)
    if r * r == n:
        _factor(r, out)
        _factor(r, out)
        return
    r = round(n ** (1 / 3))
    if r * r * r == n:
        _factor(r, out)
        _factor(r, out)
        _factor(r, out)
        return
    d = _rho(n)
    _factor(d, out)
    _factor(n // d, out)


def _sigma(x):
    factors = []
    _factor(x, factors)
    total = 1
    merged = {}
    for p, e in factors:
        merged[p] = merged.get(p, 0) + e
    for p, e in merged.items():
        total *= (p ** (e + 1) - 1) // (p - 1)
    return total


def main():
    in_dir = os.environ.get('MAKEFUN_INPUT_DIR') or '/input'
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR') or '/output'
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), 'rb') as fh:
        tokens = fh.read().split()
    count = int(tokens[0])
    values = [int(t) for t in tokens[1:1 + count]]
    known = {}
    lines = []
    for x in values:
        s = known.get(x)
        if s is None:
            s = known[x] = _sigma(x)
        lines.append(str(s))
    payload = ('\n'.join(lines) + '\n').encode()
    os.makedirs(out_dir, exist_ok=True)
    out_name = name[:-3] + '.out' if name.endswith('.in') else name + '.out'
    fd = os.open(os.path.join(out_dir, out_name),
                 os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.write(fd, payload)
    finally:
        os.close(fd)


if __name__ == '__main__':
    main()
