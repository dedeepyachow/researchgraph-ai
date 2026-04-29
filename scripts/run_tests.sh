#!/usr/bin/env bash
set -euo pipefail
ENV_FILE=.env.test pytest backend/tests -v
