#!/usr/bin/env bash
set -euo pipefail
ENV_FILE=.env.dev uvicorn backend.app.main:app --reload
