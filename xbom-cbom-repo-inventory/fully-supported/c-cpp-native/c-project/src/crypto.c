/**
 * @file crypto.c
 * @brief OpenSSL EVP and TLS 1.3 primitives for C CBOM extraction.
 */

#include <openssl/evp.h>
#include <openssl/ssl.h>
#include <openssl/sha.h>

int xbom_encrypt_aes256_gcm(const unsigned char *key, const unsigned char *iv,
                            const unsigned char *pt, int pt_len,
                            unsigned char *ct, unsigned char *tag)
{
    EVP_CIPHER_CTX *ctx = EVP_CIPHER_CTX_new();
    int len = 0, ct_len = 0;
    EVP_EncryptInit_ex(ctx, EVP_aes_256_gcm(), NULL, NULL, NULL);
    EVP_EncryptInit_ex(ctx, NULL, NULL, key, iv);
    EVP_EncryptUpdate(ctx, ct, &len, pt, pt_len);
    ct_len = len;
    EVP_EncryptFinal_ex(ctx, ct + len, &len);
    ct_len += len;
    EVP_CIPHER_CTX_ctrl(ctx, EVP_CTRL_GCM_GET_TAG, 16, tag);
    EVP_CIPHER_CTX_free(ctx);
    return ct_len;
}

SSL_CTX *xbom_create_tls13_ctx(void)
{
    SSL_CTX *ctx = SSL_CTX_new(TLS_client_method());
    if (ctx) {
        SSL_CTX_set_min_proto_version(ctx, TLS1_3_VERSION);
    }
    return ctx;
}
