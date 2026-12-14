import math
import sys


def solve_quadratic(
    a: float, b: float, c: float
) -> tuple[str, tuple[float, float] | tuple[float] | tuple[float, float, float]]:
    if not (math.isfinite(a) and math.isfinite(b) and math.isfinite(c)):
        raise ValueError("Coefficients a, b, and c must be finite numbers.")
    if a == 0.0:
        raise ValueError("Coefficient 'a' cannot be zero.")

    disc = (b ** 2) - (4.0 * a * c)

    if disc > 0.0:
        sqrt_disc = math.sqrt(disc)
        root1 = (-b + sqrt_disc) / (2.0 * a)
        root2 = (-b - sqrt_disc) / (2.0 * a)
        return ("real", (root1, root2))
    if disc == 0.0:
        root = -b / (2.0 * a)
        return ("repeated", (root,))

    real = -b / (2.0 * a)
    imag = math.sqrt(-disc) / abs(2.0 * a)
    return ("complex", (real, imag))


def main(argv: list[str]) -> int:
    if len(argv) != 4:
        print(f"Usage: {argv[0]} <a> <b> <c>", file=sys.stderr)
        return 1

    try:
        a = float(argv[1])
        b = float(argv[2])
        c = float(argv[3])
        kind, values = solve_quadratic(a, b, c)
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    if kind == "real":
        r1, r2 = values
        print(f"root 1: {r1:.5f}")
        print(f"root 2: {r2:.5f}")
    elif kind == "repeated":
        (r,) = values
        print(f"Both roots: {r:.5f}")
    else:
        real, imag = values
        sign = "-" if imag < 0 else "+"
        print(f"iroot 1: {real:.5f} {sign} {abs(imag):.5f}i")
        opposite = "+" if imag < 0 else "-"
        print(f"iroot 2: {real:.5f} {opposite} {abs(imag):.5f}i")

    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))