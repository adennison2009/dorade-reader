py.extension_module(
    'rle_decode_core',
    'rle_decode_core.cpp',
    include_directories: include_directories(pybind11_include, is_system: true),
    subdir: 'dreader',
    install: true,
    install_tag: 'runtime',
)

py.install_sources(
    ['__init__.py', 'dorade_reader.py', 'rle_decode_core.pyi'],
    subdir: 'dreader',
    install_tag: 'runtime',
)
