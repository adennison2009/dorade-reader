from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np

from dreader import DoradeFile


def main():
    fixture = Path(__file__).parent / "fixtures" / "swp.test"
    sweep = DoradeFile(fixture)

    for name, field in sweep.data.items():
        finite_gates = np.flatnonzero(np.isfinite(field))
        if finite_gates.size:
            gate = finite_gates[0]
            break
    else:
        raise AssertionError("Expected at least one finite gate in the sweep fixture")

    field.flat[gate] = np.nan

    with TemporaryDirectory() as directory:
        output = Path(directory) / "swp.edited"
        sweep.write(output)
        reopened = DoradeFile(output)
        np.testing.assert_array_equal(reopened.data[name], field)

    print(f"DORADE round trip preserved the edit to {name}")


if __name__ == "__main__":
    main()
