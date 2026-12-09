# Go Sample App — HTTP Microservice

A realistic Go HTTP microservice for testing the XBOM SBOM scanner's Go module dependency extraction.

## Overview

This project simulates a simple user management API with Redis-backed caching, demonstrating a typical Go project structure with multiple well-known dependencies.

## Project Structure

```
sample-app/
├── go.mod                          # Go module manifest (direct + indirect deps)
├── go.sum                          # Integrity hashes for all dependencies
├── cmd/
│   └── server/
│       └── main.go                 # Application entry point
├── internal/
│   ├── cache/
│   │   └── redis.go               # Redis cache wrapper (uses go-redis)
│   └── handler/
│       ├── users.go                # HTTP handlers (uses gin, logrus)
│       └── users_test.go           # Tests (uses testify)
└── README.md
```

## Dependencies

| Package | Version | Purpose |
|---------|---------|---------|
| gin-gonic/gin | v1.9.1 | HTTP web framework |
| sirupsen/logrus | v1.9.3 | Structured logging |
| uber-go/zap | v1.26.0 | High-performance logging |
| spf13/viper | v1.18.2 | Configuration management |
| go-redis/redis | v8.11.5 | Redis client |
| stretchr/testify | v1.8.4 | Testing assertions (test-only) |

## SBOM Scanner Test Points

1. **Direct vs Indirect**: The `go.mod` file explicitly marks indirect dependencies
2. **Module paths**: Tests correct PURL generation with `pkg:golang/` prefix
3. **Test dependencies**: `testify` is only imported in `_test.go` files
4. **Pseudo-versions**: Not used here, but the scanner should handle them
5. **go.sum parsing**: Verifies the scanner can cross-reference hashes
