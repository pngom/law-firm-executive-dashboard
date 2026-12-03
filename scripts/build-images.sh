#!/usr/bin/env bash
set -euo pipefail
docker build -f docker/Dockerfile.base -t law-firm-dashboard-base:0.1.0 .
docker build --build-arg BASE_IMAGE=law-firm-dashboard-base:0.1.0 -f docker/Dockerfile.dev -t law-firm-dashboard-dev:0.1.0 .
docker build -f docker/Dockerfile.runtime -t law-firm-dashboard:0.1.0 .
