"""Finite consistency checks for complex photon focusing. Requires NumPy."""
import math

import numpy as np


def unit(x):
    return x / np.linalg.norm(x)


def quadratures(u, r, b):
    """Evaluate mean counts using the normalized incident state."""
    estimates = []
    skips = 0
    for e in np.eye(len(u)):
        coefficient = 0j
        for z in (1, -1, 1j, -1j):
            v = r + z * e
            q = np.vdot(v, v).real
            if q == 0:
                skips += 1
                continue
            a = unit(v)
            mean = b + 0.5 * abs(np.vdot(a, u)) ** 2
            intensity = 2 * q * (mean - b)
            coefficient += z * intensity / 4
        estimates.append(coefficient)
    return np.array(estimates), skips


def test_phases():
    u = unit(np.array([1, 1j]))
    x, skips = quadratures(u, np.array([1, 0]), 0.17)
    assert skips == 1
    np.testing.assert_allclose(x, [0.5, 0.5j], atol=1e-14)
    print("Two-mode estimate", x)
    rng = np.random.default_rng(8171)
    for d in (2, 5, 16):
        u = unit(rng.normal(size=d) + 1j * rng.normal(size=d))
        for k in (1, d // 2, d):
            r = unit(np.where(np.arange(d) < k, u, 0))
            for b in (0.0, 0.17, 0.25):
                x, _ = quadratures(u, r, b)
                target = np.vdot(r, u).conjugate() * u
                np.testing.assert_allclose(x, target, atol=1e-14)


def test_posterior():
    # For d=2 the prior density of p is uniform on [0,1].
    nodes, weights = np.polynomial.legendre.leggauss(80)
    p = (nodes + 1) / 2
    weights = weights / 2
    grad2 = 4 * p * (1 - p)

    def integral(v):
        return weights @ v

    def fisher(f, df):
        return integral(grad2 * df ** 2 / f)

    for b in (0.0, 0.17, 0.25):
        q = b + p / 2
        # Condition on three clicks and a miss with the same probe.
        mass = integral(q ** 3 * (1 - q))
        f = q ** 3 * (1 - q) / mass
        df = q ** 2 * (3 - 4 * q) / (2 * mass)
        old = fisher(f, df)
        np.testing.assert_allclose(integral(p * f) - 0.5,
                                   integral(grad2 * df) / 8, atol=1e-13)
        expected = 0.0
        for likelihood, slope in ((q, 0.5), (1 - q, -0.5)):
            pr = integral(f * likelihood)
            post = f * likelihood / pr
            deriv = (df * likelihood + slope * f) / pr
            expected += pr * fisher(post, deriv)
        gain = integral(f * p * (1 - p) / (q * (1 - q)))
        np.testing.assert_allclose(expected - old, gain, atol=1e-13)
        assert 0 < gain <= 8
        print("Background", b, "mean Fisher gain", round(gain, 8))


def test_sizes():
    for d in (2, 3, 4, 7, 8, 17, 64, 319, 1024):
        for rounds in (1, 2, 3, 4, 5, 7, 20, 200):
            length = min(rounds, d.bit_length() - 1)
            # Use integer comparisons to round the roots exactly.
            sizes = [next(k for k in range(1, d + 1)
                          if k ** length >= d ** i)
                     for i in range(length + 1)]
            assert sizes[0] == 1 and sizes[-1] == d
            assert sum(1 / k for k in sizes) <= 2
            assert sum(sizes[1:]) <= 3 * d
            ratios = sum(m / k for k, m in zip(sizes, sizes[1:]))
            term = rounds * math.expm1(math.log(d) / rounds)
            assert ratios <= 8 * term
    print("Rounded stage costs checked")


if __name__ == "__main__":
    test_phases()
    test_posterior()
    test_sizes()
    print("OK")
