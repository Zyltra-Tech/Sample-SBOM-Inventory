# Multi-stage build Dockerfile
# Stage 1: Build stage
FROM golang:1.22-alpine AS builder

WORKDIR /src
COPY . .
RUN CGO_ENABLED=0 go build -o /bin/app ./main.go

# Stage 2: Final runtime image
FROM gcr.io/distroless/static-debian12:nonroot AS runner

WORKDIR /
COPY --from=builder /bin/app /app

USER nonroot:nonroot
ENTRYPOINT ["/app"]
