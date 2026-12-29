project(
    'dorade-reader',
    'cpp',
    version: '1.0',
    license: '0BSD',
    meson_version: '>=1.1.0',
    default_options: ['cpp_std=c++17'],
)

py = import('python').find_installation(pure: false)
# Use the headers from the Python build environment on all platforms.
pybind11_include = run_command(
    py, '-c', 'import pybind11; print(pybind11.get_include())',
    check: true,
).stdout().strip()

subdir('src')
