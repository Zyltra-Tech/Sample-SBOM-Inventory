# Linux ELF 64-bit Binary Fixture

Demonstrates:
- Zero-CLI direct binary inspection of ELF header and `.dynamic` section
- Extraction of `DT_NEEDED` shared object dependencies:
  - `libc.so.6`
  - `libssl.so.3`
  - `libcrypto.so.3`
