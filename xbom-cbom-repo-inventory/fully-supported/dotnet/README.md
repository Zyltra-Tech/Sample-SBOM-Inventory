# .NET / NuGet Sample Project

A modern .NET 8 Web API project utilizing NuGet package management with lockfile support.

## Manifests & Lockfiles
- SampleApp.csproj — Project definition with PackageReference tags
- packages.config — Legacy NuGet manifest reference
- packages.lock.json — Exact reproducible dependency lockfile

## Dependencies
- Newtonsoft.Json@13.0.3 (direct)
- Serilog.AspNetCore@8.0.0 (direct)
- Microsoft.EntityFrameworkCore.SqlServer@8.0.0 (direct)
- Swashbuckle.AspNetCore@6.5.0 (direct)
- Serilog@3.1.1 (transitive)
