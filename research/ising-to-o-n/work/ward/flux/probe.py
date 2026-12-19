# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.0"]
# ///
"""Two-plane tests on small periodic clock cylinders. Run with uv run probe.py."""
from __future__ import annotations

import os
for name in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[name] = "1"

import numpy as np


def sectors(q: int, side: int, beta: float):
    """Sector p consists of functions f(theta+c)=exp(2 pi i p c/q) f(theta)."""
    count = q ** (side * side - 1)
    spin = np.exp(2j * np.pi * np.arange(q) / q)
    index = np.arange(count)[:, None] // (q ** np.arange(side * side))[None, :] % q
    assert not np.any(index[:, -1])
    field = spin[index].reshape(-1, side, side)
    energy = sum((field.conj() * np.roll(field, -1, axis=ax)).real.sum(axis=(1, 2)) for ax in (1, 2))
    wall = 0.5 * (energy[:, None] + energy[None, :])
    vector = field.reshape(count, -1)
    dot = vector.conj() @ vector.T
    for p in range(q // 2 + 1):
        matrix = np.zeros_like(dot)
        derivative = np.zeros_like(dot)
        for shift, z in enumerate(spin):
            vertical = (dot * z).real
            block = spin[p * shift % q] * np.exp(beta * (vertical + wall))
            matrix += block
            derivative += block * (vertical - 0.5 * wall)
        assert np.max(np.abs(matrix - matrix.conj().T)) <= 5e-12 * np.max(np.abs(matrix))
        eigen, base = np.linalg.eigh(matrix)
        if p == 0:
            top = eigen[-1]
        ratio = eigen / top
        assert np.min(ratio) >= -1e-12
        ratio = np.maximum(ratio, 0)
        change = (base.conj().T @ derivative @ base) / top
        if p == 0:
            vacuum = float(change[-1, -1].real)
        change[np.diag_indices(count)] -= ratio * vacuum
        # p and -p are complex conjugate sectors.
        repeat = 1 if 2 * p % q == 0 else 2
        yield repeat, ratio, change


def experiment(q: int, side: int, beta: float):
    gaps = [side, 2 * side, 3 * side]
    rows = {gap: np.zeros(9) for gap in gaps}
    for repeat, eigen, C in sectors(q, side, beta):
        H = -np.log(np.where(eigen > 0, eigen, 1))
        diag = np.diag(C).real
        modulus = np.abs(C) ** 2
        difference = eigen[:, None] - eigen[None, :]
        same_block = np.abs(difference) <= 1e-11
        for gap, row in rows.items():
            w = eigen ** (gap - 1)
            z = (w * eigen) ** 2
            row += repeat * np.array([
                z.sum(),
                np.sum(w * w * eigen * diag),
                np.sum(z * H),
                np.dot(w, modulus @ w),
                np.sum(w * w * eigen * diag * H),
                np.sum(z * H**2),
                np.dot(w, (modulus * same_block) @ w),
                np.dot(eigen ** (gap-2), (modulus * difference**2) @ (eigen ** (gap-2))),
                (np.dot(eigen ** (gap-3), (modulus * difference**4) @ (eigen ** (gap-3)))
                 if gap >= 3 else np.nan),
            ])
    return rows


def report(q, side, beta, rows):
    for gap, (Z, L, E, U, X, V, D, W1, W2) in rows.items():
        # The Hilbert-Schmidt target is H, not the one-step approximation 1-A.
        centered = (U - L**2 / Z, X - L * E / Z, V - E**2 / Z)
        u, x, v = centered
        b = W1 / W2
        improved_U = U - b * W1
        print(f"{q},{side},{beta:.9f},{gap},{Z:.9g},{-X/U:.9g},{1-X*X/U/V:.9g},"
              f"{(U-D)/U:.9g},{-x/u:.9g},{1-x*x/u/v:.9g},{b:.9g},"
              f"{-X/improved_U:.9g},{1-X*X/improved_U/V:.9g}", flush=True)


def main():
    ising = 0.221654626
    xy = 0.45420
    print("q,side,beta,gap,Z,c,gram_defect,off_diagonal_fraction,centered_c,centered_defect,b,improved_c,improved_defect")
    two = experiment(2, 2, ising)
    report(2, 2, ising, two)
    report(2, 3, ising, experiment(2, 3, ising))
    four = experiment(4, 2, 2 * ising)
    for gap, (Z, L, E, U, X, V, _, _, _) in two.items():
        expected = [Z**2, Z*L, 2*Z*E, (Z*U + L**2)/2, Z*X + L*E, 2*(Z*V + E**2)]
        np.testing.assert_allclose(four[gap][:6], expected, atol=2e-12, rtol=2e-10)
    report(4, 2, 2 * ising, four)
    for q in (6, 8, 10):
        report(q, 2, xy, experiment(q, 2, xy))


if __name__ == "__main__":
    main()
