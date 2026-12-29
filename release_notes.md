## Release Notes

### v1.0

- Open sweeps from a file path or binary stream. The reader detects byte order and handles uncompressed and HRD-compressed 16-bit gate data.
- Access radar fields as NumPy arrays, update existing values, and write the edited sweep to a file or stream.
- Install wheels for CPython 3.9–3.15 on Linux, macOS, and Windows, with x64 and ARM64 builds. Windows ARM64 wheels start at CPython 3.11.
- Each wheel runs a smoke test that edits a real sweep, writes it, and verifies the edit after reopening it.
