# C/C++ Native — XBOM Sample Inventory

This section tests XBOM's ability to inspect **native C/C++ projects** and their
compiled binaries for library dependencies.

## What XBOM Inspects

| Artifact Type | Inspection Method | Extracted Data |
|---|---|---|
| ELF binaries | `DT_NEEDED` entries in `.dynamic` section | Shared library dependencies |
| PE binaries | Import Directory Table entries | DLL imports |
| Makefiles | Linker flags (`-l`) | Library link targets |
| CMakeLists.txt | `find_package` / `target_link_libraries` | Build-time dependencies |
| Source code | `#include` directives, `dlopen()` calls | Header / runtime dependencies |

## Directory Structure

```
c-cpp-native/
├── c-project/           # C project with Makefile, linking libssl/libcurl/libz
│   ├── src/main.c
│   ├── src/network.c
│   ├── src/network.h
│   ├── Makefile
│   └── README.md
├── cpp-project/         # C++ project with CMake, linking Boost and fmt
│   ├── src/main.cpp
│   ├── src/processor.cpp
│   ├── src/processor.h
│   ├── CMakeLists.txt
│   └── README.md
└── binary-fixtures/     # Documented binary test fixtures (ELF + PE)
    ├── elf/
    ├── pe/
    └── generate_test_binaries.py
```

## How Binary Analysis Works

### ELF (Linux)

XBOM reads the ELF `.dynamic` section and extracts `DT_NEEDED` entries. Each entry
names a shared object that the binary requires at load time (e.g., `libssl.so.3`).

### PE (Windows)

XBOM reads the PE Import Directory Table, which lists every DLL the executable
imports symbols from (e.g., `KERNEL32.dll`, `VCRUNTIME140.dll`).

## Binary Fixtures

The `binary-fixtures/` directory contains **description files** (not actual binaries).
To create real test binaries, use the included `generate_test_binaries.py` script or
compile the source projects yourself.

> **Note:** Never commit untrusted binaries to the repository. Always compile from
> source or use the generation script.
