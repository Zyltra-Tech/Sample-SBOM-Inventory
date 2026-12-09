# Java Maven Sample Projects

This directory contains Java/Maven sample projects for testing XBOM SBOM scanner's Maven dependency extraction capabilities.

## Projects

### simple-app/

A Spring Boot REST API demonstrating:
- Parent POM version inheritance (`spring-boot-starter-parent`)
- Property-based version interpolation (`${jackson.version}`)
- Scope-based dependency classification (compile, runtime, provided, test)

### parent-pom-app/

A multi-module Maven project demonstrating:
- `<dependencyManagement>` version inheritance
- Parent-child POM relationships
- Version resolution from parent to child modules

### jar-metadata/

A JAR metadata test fixture demonstrating:
- `META-INF/MANIFEST.MF` extraction
- `META-INF/maven/` `pom.properties` parsing
- Embedded POM extraction for component identification

## SBOM Scanner Test Points

1. **Scope mapping**: compile → production, test → development, runtime → production, provided → production
2. **Version inheritance**: Dependencies without versions inherit from parent/dependencyManagement
3. **Property interpolation**: `${property.name}` should be resolved to actual values
4. **JAR identification**: Components identified from JAR metadata without a build manifest
