#!/bin/bash
cd "$(dirname "$0")"
docker compose run --rm --build tests
open reports/report.html