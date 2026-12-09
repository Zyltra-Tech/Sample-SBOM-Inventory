/**
 * @file main.c
 * @brief Sample C program demonstrating dynamic library loading and usage.
 *
 * This program references libssl, libcurl, and libz to demonstrate how XBOM
 * detects native library dependencies through source analysis and binary
 * inspection (DT_NEEDED / PE Import Table).
 *
 * TEST FIXTURE — not intended as production code.
 */

#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "network.h"

/* Platform-specific dynamic loading */
#ifdef _WIN32
    #include <windows.h>
    typedef HMODULE lib_handle_t;
    #define LIB_OPEN(name)    LoadLibraryA(name)
    #define LIB_SYM(h, sym)   (void *)GetProcAddress(h, sym)
    #define LIB_CLOSE(h)      FreeLibrary(h)
    #define LIB_ERROR()       "LoadLibrary failed"
#else
    #include <dlfcn.h>
    typedef void *lib_handle_t;
    #define LIB_OPEN(name)    dlopen(name, RTLD_LAZY)
    #define LIB_SYM(h, sym)   dlsym(h, sym)
    #define LIB_CLOSE(h)      dlclose(h)
    #define LIB_ERROR()       dlerror()
#endif

/* OpenSSL headers */
#include <openssl/ssl.h>
#include <openssl/err.h>
#include <openssl/evp.h>

/* zlib header */
#include <zlib.h>

/**
 * Initialize OpenSSL library.
 * Links against libssl and libcrypto.
 */
static int init_openssl(void)
{
    SSL_library_init();
    SSL_load_error_strings();
    OpenSSL_add_all_algorithms();

    printf("[+] OpenSSL %s initialized\n", SSLeay_version(SSLEAY_VERSION));
    return 0;
}

/**
 * Demonstrate zlib compression (links against libz).
 */
static int demo_zlib_compress(const char *input)
{
    uLong src_len = (uLong)strlen(input) + 1;
    uLong dst_len = compressBound(src_len);
    Bytef *compressed = (Bytef *)malloc(dst_len);

    if (!compressed) {
        fprintf(stderr, "[-] malloc failed\n");
        return -1;
    }

    int rc = compress(compressed, &dst_len, (const Bytef *)input, src_len);
    if (rc != Z_OK) {
        fprintf(stderr, "[-] compress() returned %d\n", rc);
        free(compressed);
        return -1;
    }

    printf("[+] zlib: compressed %lu -> %lu bytes (ratio %.1f%%)\n",
           (unsigned long)src_len, (unsigned long)dst_len,
           100.0 * (1.0 - (double)dst_len / (double)src_len));

    free(compressed);
    return 0;
}

/**
 * Demonstrate dynamic loading of a shared library at runtime.
 */
static int demo_dynamic_load(void)
{
#ifdef _WIN32
    const char *lib_name = "libcurl.dll";
#elif defined(__APPLE__)
    const char *lib_name = "libcurl.dylib";
#else
    const char *lib_name = "libcurl.so.4";
#endif

    printf("[*] Attempting to dynamically load: %s\n", lib_name);

    lib_handle_t handle = LIB_OPEN(lib_name);
    if (!handle) {
        fprintf(stderr, "[-] Could not load %s: %s\n", lib_name, LIB_ERROR());
        return -1;
    }

    /* Look up curl_version symbol */
    typedef const char *(*curl_version_fn)(void);
    curl_version_fn version_fn = (curl_version_fn)LIB_SYM(handle, "curl_version");
    if (version_fn) {
        printf("[+] Dynamically loaded curl version: %s\n", version_fn());
    }

    LIB_CLOSE(handle);
    return 0;
}

int main(int argc, char *argv[])
{
    printf("=== XBOM C Native Sample ===\n\n");

    /* Initialize OpenSSL (libssl, libcrypto) */
    if (init_openssl() != 0) {
        return EXIT_FAILURE;
    }

    /* Demonstrate zlib (libz) */
    demo_zlib_compress("Hello from XBOM sample inventory!");

    /* Demonstrate dynamic loading (libcurl) */
    demo_dynamic_load();

    /* Demonstrate network fetch (libcurl - static linking) */
    const char *url = (argc > 1) ? argv[1] : "https://httpbin.org/get";
    network_fetch(url);

    printf("\n=== Done ===\n");
    return EXIT_SUCCESS;
}
