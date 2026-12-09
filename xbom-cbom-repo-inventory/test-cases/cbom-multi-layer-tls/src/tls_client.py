"""
Multi-layer TLS client connecting to Envoy edge listener using TLSv1.3
and pinning server certificate verification.
"""

import ssl


def build_strict_tls13_context(ca_file: str = "certs/edge-tls.crt") -> ssl.SSLContext:
    ctx = ssl.create_default_context(cafile=ca_file)
    ctx.minimum_version = ssl.TLSVersion.TLSv1_3
    ctx.maximum_version = ssl.TLSVersion.TLSv1_3
    return ctx
