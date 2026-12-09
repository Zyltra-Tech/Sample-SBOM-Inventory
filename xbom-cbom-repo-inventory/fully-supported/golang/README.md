# Go Sample Projects

This directory contains Go sample projects for testing XBOM SBOM scanner's Go module dependency extraction capabilities.

## Projects

### sample-app/

A realistic Go HTTP microservice using popular Go packages:

- **Framework**: Gin web framework
- **Logging**: Logrus and Zap structured loggers
- **Configuration**: Viper configuration management
- **Caching**: Go-Redis client
- **Testing**: Testify assertion library

Tests the scanner's ability to:
- Parse `go.mod` for direct and indirect dependencies
- Parse `go.sum` for integrity verification hashes
- Distinguish between direct and indirect (transitive) dependencies
- Identify test-only dependencies
- Generate correct `pkg:golang/` PURLs
