# PocketBase image for Practice Sync (hosted backend — Fly.io / Railway / any container host).
# Single static binary + baked-in migrations. The SQLite data lives on a mounted volume
# (see fly.toml [[mounts]]), so it survives restarts and image rebuilds.
#
# Migrations are the SAME files used for local dev (tool/dev/pb_migrations) — this Dockerfile
# is built with the REPO ROOT as context so it can COPY them (see deploy note below).
#
#   Build context = repo root:  fly deploy --config deploy/pocketbase/fly.toml --dockerfile deploy/pocketbase/Dockerfile .
#
FROM alpine:3.20

ARG PB_VERSION=0.40.6
ARG PB_SHA256=0e1f609158ed945f809f8a02ae012aa0427129c66ebb63c1aee76f2c0309373f
RUN apk add --no-cache unzip ca-certificates
ADD https://github.com/pocketbase/pocketbase/releases/download/v${PB_VERSION}/pocketbase_${PB_VERSION}_linux_amd64.zip /tmp/pb.zip
RUN echo "${PB_SHA256}  /tmp/pb.zip" | sha256sum -c - \
    && unzip /tmp/pb.zip -d /pb/ \
    && rm -f /tmp/pb.zip

# One source of truth for the schema: the same migrations local dev uses.
COPY tool/dev/pb_migrations /pb/pb_migrations

EXPOSE 8080
CMD ["/pb/pocketbase", "serve", "--http=0.0.0.0:8080", "--dir=/pb/pb_data", "--migrationsDir=/pb/pb_migrations"]
