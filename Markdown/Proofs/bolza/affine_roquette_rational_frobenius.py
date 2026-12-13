#!/usr/bin/env python3
"""Read and normalize rows of the affine Roquette Frobenius matrix."""

import argparse
import json
from pathlib import Path

from sage.all import Matrix, QQ, Qp, ZZ


def normalized_rows(path, field, square_root_sign):
    """Return rows normalized by the chosen square root epsilon*pi**2 of five."""
    epsilon = field(-1).sqrt()
    if epsilon.residue() != 2:
        epsilon = -epsilon
    epsilon *= square_root_sign
    rows = {}
    for line in path.read_text().splitlines():
        data = json.loads(line)
        i = data["row"]
        assert i not in rows
        row = []
        for j, serialized in enumerate(data["coefficients"]):
            component = (j-i+2) % 4
            values = [QQ(value) for value in serialized]
            assert all(not value or place == component for place, value in enumerate(values))
            coefficient = values[component] if component < len(values) else 0
            exponent = (component+i%4-j%4-2)//4
            precision = (data["pi_precision"]+i%4-j%4+1)//4
            row.append((field(coefficient)*field(-5)**exponent/epsilon).add_bigoh(precision))
        rows[i] = row
    return rows


def scaled_characteristic(rows):
    """Take the exact characteristic polynomial of an integral representative."""
    dimension = len(rows)
    assert sorted(rows) == list(range(dimension))
    scale = int(max(0, -min(a.valuation() for row in rows.values() for a in row)))
    matrix = Matrix(ZZ, [[ZZ((5**scale*a).lift()) for a in rows[i]] for i in range(dimension)])
    return scale, matrix.charpoly("T", algorithm="flint")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("rows", type=Path)
    parser.add_argument("--square-root-sign", type=int, choices=(-1, 1), default=1)
    parser.add_argument("--traces", action="store_true")
    options = parser.parse_args()
    field = Qp(5, prec=30)
    rows = normalized_rows(options.rows, field, options.square_root_sign)
    dimension = len(next(iter(rows.values())))
    print(json.dumps({
        "completed_rows": len(rows),
        "matrix_dimension": dimension,
        "minimum_entry_precision": min(entry.precision_absolute() for row in rows.values() for entry in row),
        "minimum_entry_valuation": min(entry.valuation() for row in rows.values() for entry in row),
    }, default=int))
    if options.traces:
        if sorted(rows) != list(range(dimension)):
            parser.error("trace check requires every row")
        scale, characteristic = scaled_characteristic(rows)
        power_sums = {}
        for j, expected in enumerate((0, QQ(8)/5, 0, QQ(8)/5, QQ(6)/5, QQ(104)/125, QQ(392)/125), 1):
            power_sums[j] = -j*characteristic[dimension-j] - sum(
                characteristic[dimension-i]*power_sums[j-i] for i in range(1, j)
            )
            trace = QQ(power_sums[j])/5**(scale*j)
            print(f"power {j}: error valuation {(trace-expected).valuation(5)}, opposite sign {((-1)**j*trace-expected).valuation(5)}")


if __name__ == "__main__":
    main()
