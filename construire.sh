#!/bin/sh
# Construit le site avec l'identité légale du projet Lokayi.
cd "$(dirname "$0")" && set -a && . ../Locapay/.env.prod && set +a && python3 build.py
