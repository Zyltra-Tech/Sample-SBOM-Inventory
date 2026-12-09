/**
 * @file network.h
 * @brief Network utility functions using libcurl.
 *
 * TEST FIXTURE — demonstrates libcurl header inclusion for XBOM scanning.
 */

#ifndef NETWORK_H
#define NETWORK_H

#include <curl/curl.h>

/**
 * Fetch content from the given URL using libcurl.
 *
 * @param url  The URL to fetch.
 * @return 0 on success, non-zero on failure.
 */
int network_fetch(const char *url);

/**
 * POST JSON data to the given URL.
 *
 * @param url   The target URL.
 * @param json  JSON payload string.
 * @return 0 on success, non-zero on failure.
 */
int network_post_json(const char *url, const char *json);

#endif /* NETWORK_H */
