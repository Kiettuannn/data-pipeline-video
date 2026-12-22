#!/bin/sh
set -e

mc alias set local http://minio:9000 "${MINIO_ACCESS_KEY}" "${MINIO_SECRET_KEY}"
mc mb --ignore-existing "local/${LANDING_BUCKET}"
mc mb --ignore-existing "local/${BRONZE_BUCKET}"
mc mb --ignore-existing "local/${QUARANTINE_BUCKET}"