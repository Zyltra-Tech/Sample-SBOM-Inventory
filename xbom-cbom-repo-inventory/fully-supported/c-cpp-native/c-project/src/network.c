/**
 * @file network.c
 * @brief Networking utility implementation using libcurl.
 *
 * This file demonstrates usage of libcurl's easy API for HTTP requests.
 * XBOM should detect the libcurl dependency through #include directives
 * and through linker flags in the Makefile.
 *
 * TEST FIXTURE — not intended as production code.
 */

#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#include <curl/curl.h>
#include <curl/easy.h>

#include "network.h"

/**
 * libcurl write callback — receives response body data.
 */
static size_t write_callback(void *contents, size_t size, size_t nmemb,
                             void *userp)
{
    size_t total = size * nmemb;
    (void)userp; /* unused in this sample */

    printf("%.*s", (int)total, (const char *)contents);
    return total;
}

int network_fetch(const char *url)
{
    CURL *curl;
    CURLcode res;

    curl_global_init(CURL_GLOBAL_DEFAULT);
    curl = curl_easy_init();
    if (!curl) {
        fprintf(stderr, "[-] curl_easy_init() failed\n");
        return -1;
    }

    /* Configure the request */
    curl_easy_setopt(curl, CURLOPT_URL, url);
    curl_easy_setopt(curl, CURLOPT_WRITEFUNCTION, write_callback);
    curl_easy_setopt(curl, CURLOPT_FOLLOWLOCATION, 1L);
    curl_easy_setopt(curl, CURLOPT_TIMEOUT, 30L);
    curl_easy_setopt(curl, CURLOPT_USERAGENT, "xbom-sample/1.0");

    /* Enable SSL verification (requires libssl/libcrypto) */
    curl_easy_setopt(curl, CURLOPT_SSL_VERIFYPEER, 1L);
    curl_easy_setopt(curl, CURLOPT_SSL_VERIFYHOST, 2L);

    printf("[*] Fetching: %s\n", url);
    res = curl_easy_perform(curl);

    if (res != CURLE_OK) {
        fprintf(stderr, "[-] curl_easy_perform() failed: %s\n",
                curl_easy_strerror(res));
        curl_easy_cleanup(curl);
        curl_global_cleanup();
        return -1;
    }

    long http_code = 0;
    curl_easy_getinfo(curl, CURLINFO_RESPONSE_CODE, &http_code);
    printf("\n[+] HTTP %ld\n", http_code);

    curl_easy_cleanup(curl);
    curl_global_cleanup();
    return 0;
}

int network_post_json(const char *url, const char *json)
{
    CURL *curl;
    CURLcode res;
    struct curl_slist *headers = NULL;

    curl_global_init(CURL_GLOBAL_DEFAULT);
    curl = curl_easy_init();
    if (!curl) {
        fprintf(stderr, "[-] curl_easy_init() failed\n");
        return -1;
    }

    /* Set JSON content type header */
    headers = curl_slist_append(headers, "Content-Type: application/json");

    curl_easy_setopt(curl, CURLOPT_URL, url);
    curl_easy_setopt(curl, CURLOPT_HTTPHEADER, headers);
    curl_easy_setopt(curl, CURLOPT_POSTFIELDS, json);
    curl_easy_setopt(curl, CURLOPT_WRITEFUNCTION, write_callback);
    curl_easy_setopt(curl, CURLOPT_USERAGENT, "xbom-sample/1.0");

    printf("[*] POST %s\n", url);
    res = curl_easy_perform(curl);

    if (res != CURLE_OK) {
        fprintf(stderr, "[-] curl_easy_perform() failed: %s\n",
                curl_easy_strerror(res));
    }

    curl_slist_free_all(headers);
    curl_easy_cleanup(curl);
    curl_global_cleanup();
    return (res == CURLE_OK) ? 0 : -1;
}
