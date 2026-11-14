# Single-stage production Dockerfile
FROM alpine:3.19.1

LABEL maintainer="XBOM Team <xbom@example.com>"
LABEL version="1.0.0"

RUN apk add --no-cache ca-certificates curl tzdata

WORKDIR /app
COPY app.sh /app/app.sh
RUN chmod +x /app/app.sh

EXPOSE 8080
USER nobody

ENTRYPOINT ["/app/app.sh"]
