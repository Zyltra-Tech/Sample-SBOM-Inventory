# XBOM Sample: npm Project (REST API)

A sample Express.js REST API application using npm as the package manager with a `package-lock.json` (lockfile version 3).

## Purpose

This fixture tests the XBOM scanner's ability to:
- Parse `package.json` for direct dependencies and devDependencies
- Parse `package-lock.json` v3 format for resolved versions and transitive dependencies
- Detect ES module `import` statements in source code
- Detect CommonJS `require()` calls in source code
- Detect dynamic `import()` expressions
- Correctly classify production vs. development dependencies
- Reconstruct dependency relationships from the lockfile

## Project Structure

```
npm-project/
├── package.json
├── package-lock.json
├── src/
│   ├── index.js          # ES module imports (express, cors, helmet, morgan)
│   ├── config.js          # CommonJS require (dotenv, joi)
│   ├── logger.js          # CommonJS require (winston)
│   └── routes/
│       └── users.js       # Dynamic import (joi)
└── README.md
```

## Dependencies

### Production
| Package | Version | Purpose |
|---------|---------|---------|
| express | 4.18.2 | Web framework |
| cors | 2.8.5 | Cross-origin resource sharing |
| helmet | 7.1.0 | Security headers |
| morgan | 1.10.0 | HTTP request logger |
| dotenv | 16.3.1 | Environment variable loading |
| joi | 17.11.0 | Input validation |
| winston | 3.11.0 | Logging library |

### Development
| Package | Version | Purpose |
|---------|---------|---------|
| eslint | 8.56.0 | Linting |
| jest | 29.7.0 | Testing framework |
| nodemon | 3.0.2 | Auto-restart on changes |
| @types/express | 4.17.21 | TypeScript type definitions |
| typescript | 5.3.3 | TypeScript compiler |

## Package Manager

- **npm** (any recent version)
- **Lockfile format**: `package-lock.json` v3

## Notes

- This project uses both ES module syntax (`import`) and CommonJS (`require`) to test both detection methods.
- The `src/routes/users.js` file demonstrates dynamic `import()` usage.
- No `node_modules/` directory is included.
