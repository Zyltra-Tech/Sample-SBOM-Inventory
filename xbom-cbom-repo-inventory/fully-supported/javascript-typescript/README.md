# JavaScript / TypeScript Ecosystem Samples

This directory contains sample projects for testing XBOM scanner support across the JavaScript and TypeScript ecosystem, covering all major package managers and lockfile formats.

## Sub-Projects

| Project | Package Manager | Lockfile Format | Description |
|---------|----------------|-----------------|-------------|
| [npm-project/](./npm-project/) | npm | `package-lock.json` (v3) | REST API built with Express.js |
| [yarn-classic-project/](./yarn-classic-project/) | Yarn v1 (Classic) | `yarn.lock` (v1 format) | React frontend application |
| [yarn-berry-project/](./yarn-berry-project/) | Yarn v4 (Berry) | `yarn.lock` (Berry YAML format) | Next.js application with Prisma |
| [shrinkwrap-project/](./shrinkwrap-project/) | npm (shrinkwrap) | `npm-shrinkwrap.json` | CLI tool built with Commander.js |

## What These Samples Test

### Manifest Parsing
- `package.json` dependency and devDependency extraction
- Scoped package names (e.g., `@reduxjs/toolkit`, `@prisma/client`)
- ES module vs CommonJS detection

### Lockfile Parsing
- **npm lockfile v3** — JSON format with `packages` entries keyed by `node_modules/` paths
- **Yarn Classic** — Custom text format with `resolved` URLs and `integrity` hashes
- **Yarn Berry** — YAML-like format with `__metadata`, resolution entries, and checksums
- **npm-shrinkwrap.json** — Identical structure to package-lock.json but higher precedence

### Source Code Analysis
- `import` statements (ES modules)
- `require()` calls (CommonJS)
- Dynamic `import()` expressions
- TypeScript `import` statements
- JSX/TSX component imports

### Dependency Relationships
- Direct vs. transitive dependency classification
- Production vs. development scope determination
- Dependency graph reconstruction from lockfiles

## PURL Format

All JavaScript/TypeScript packages use the `pkg:npm/` PURL type:
- Regular packages: `pkg:npm/express@4.18.2`
- Scoped packages: `pkg:npm/%40reduxjs/toolkit@2.0.1`

## Notes

- No `node_modules/` directories are included — only manifest and lockfile data.
- Lockfiles are structurally valid but may contain a reduced set of transitive dependencies for testing purposes.
- Source files contain realistic imports but are simplified for clarity.
