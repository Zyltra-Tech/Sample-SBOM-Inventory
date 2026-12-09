#include <openssl/evp.h>

namespace xbom {

const EVP_CIPHER* select_aead_cipher() {
    return EVP_chacha20_poly1305();
}

const EVP_MD* select_digest() {
    return EVP_sha384();
}

EVP_PKEY* generate_ed25519_key() {
    EVP_PKEY_CTX* pctx = EVP_PKEY_CTX_new_id(EVP_PKEY_ED25519, nullptr);
    EVP_PKEY* pkey = nullptr;
    if (pctx) {
        EVP_PKEY_keygen_init(pctx);
        EVP_PKEY_keygen(pctx, &pkey);
        EVP_PKEY_CTX_free(pctx);
    }
    return pkey;
}

} // namespace xbom
