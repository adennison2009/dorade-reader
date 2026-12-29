# DORADE Reader

Requires Python 3.9 or later. Windows ARM64 wheels require Python 3.11 or later.
Install with `pip install dorade-reader`.
Import `DoradeFile` from `dreader` or `dorade_reader` compatibility module.

`DoradeFile(path)` reads a DORADE radar sweep into memory and closes the file
it opened. It also accepts an open binary stream, which the caller closes.

```python
from dreader import DoradeFile

sweep = DoradeFile("input.swp")
field_name = next(iter(sweep.data))
field = sweep.data[field_name]
field[0, :] = float("nan")
sweep.write("edited.swp")
```

- `data` maps parameter names to two-dimensional NumPy `float32` arrays, with
  rays on the first axis and range gates on the second. Missing values are
  represented by NaN. Update entries in place or replace them with arrays of
  the same dtype and shape.
- `params` maps parameter names to DORADE descriptor dictionaries.
  `get_param(name)` retrieves a descriptor. `rays` contains per-ray metadata
  dictionaries and `dist_cells` contains range gate distances when available.
  `get_sweep(name)` returns the range and angle coordinates and field values.
- `write(path_or_stream)` writes updated data into the existing sweep layout.
  You can add entries to the in-memory dictionaries for analysis. Writing
  serializes the original fields and ray layout. Calling `write()` overwrites
  the original path when the input was opened by filename.

For development, install the build requirements from `pyproject.toml` and
make sure a C++17 compiler and Ninja are available. Run `make install` for
an editable install.

## License

dorade-reader is available under the [BSD Zero Clause License](LICENSE).
The C++ HRD decoder is a transcription of the original Numba implementation.
