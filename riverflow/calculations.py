"""Numerical integration functions for RiverFlow."""
import numpy as np


def _validate_xy(x, y):
    x = np.asarray(x, dtype=float)
    y = np.asarray(y, dtype=float)
    if x.ndim != 1 or y.ndim != 1 or len(x) != len(y):
        raise ValueError("x and y must be one-dimensional arrays of equal length.")
    if len(x) < 2:
        raise ValueError("At least two observations are required.")
    if not np.isfinite(x).all() or not np.isfinite(y).all():
        raise ValueError("Measurements must be finite numbers.")
    if np.any(np.diff(x) <= 0):
        raise ValueError("Coordinates must be strictly increasing.")
    return x, y


def equal_spacing(x, rtol=1e-5, atol=1e-8):
    x = np.asarray(x, dtype=float)
    dx = np.diff(x)
    return len(dx) > 0 and np.allclose(dx, dx[0], rtol=rtol, atol=atol)


def trapezoidal(x, y):
    """Composite trapezoidal rule; supports unequal spacing."""
    x, y = _validate_xy(x, y)
    return float(np.sum(np.diff(x) * (y[:-1] + y[1:]) / 2))


def simpson_13(x, y):
    """Composite Simpson 1/3 rule: equal spacing and an even interval count."""
    x, y = _validate_xy(x, y)
    n = len(x) - 1
    if n < 2 or n % 2:
        raise ValueError("Simpson 1/3 requires an even number of intervals (n = 2, 4, 6, ...).")
    if not equal_spacing(x):
        raise ValueError("Simpson 1/3 requires equally spaced coordinates.")
    h = (x[-1] - x[0]) / n
    total = y[0] + y[-1]
    total += 4 * np.sum(y[1:-1:2])
    total += 2 * np.sum(y[2:-1:2])
    return float(h * total / 3)


def simpson_38(x, y):
    """Composite Simpson 3/8 rule: equal spacing and interval count divisible by 3."""
    x, y = _validate_xy(x, y)
    n = len(x) - 1
    if n < 3 or n % 3:
        raise ValueError("Simpson 3/8 requires an interval count divisible by 3 (n = 3, 6, 9, ...).")
    if not equal_spacing(x):
        raise ValueError("Simpson 3/8 requires equally spaced coordinates.")
    h = (x[-1] - x[0]) / n
    total = y[0] + y[-1]
    for i in range(1, n):
        total += (2 if i % 3 == 0 else 3) * y[i]
    return float(3 * h * total / 8)


def integrate(method, x, y):
    methods = {
        "Trapezoidal Rule": trapezoidal,
        "Simpson's 1/3 Rule": simpson_13,
        "Simpson's 3/8 Rule": simpson_38,
    }
    if method not in methods:
        raise ValueError(f"Unknown method: {method}")
    return methods[method](x, y)


def available_method_results(x, y):
    results = {}
    for method in ("Trapezoidal Rule", "Simpson's 1/3 Rule", "Simpson's 3/8 Rule"):
        try:
            results[method] = integrate(method, x, y)
        except ValueError as exc:
            results[method] = str(exc)
    return results


def discharge_profile(depth, velocity):
    depth = np.asarray(depth, dtype=float)
    velocity = np.asarray(velocity, dtype=float)
    if len(depth) != len(velocity):
        raise ValueError("Depth and velocity arrays must have equal length.")
    if np.any(depth < 0) or np.any(velocity < 0):
        raise ValueError("Depth and velocity cannot be negative.")
    return depth * velocity


def percent_difference(value, reference):
    if reference == 0:
        return None
    return abs(value - reference) / abs(reference) * 100
