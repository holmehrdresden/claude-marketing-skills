#!/usr/bin/env bash
# Creates a job folder with the shared base.css and fonts.
# Usage: bash setup.sh <job-dir> <skill-dir>
set -e
JOB="$1"; SKILL="$2"
mkdir -p "$JOB/img"
cp "$SKILL"/assets/templates/base.css "$JOB/"
cd "$JOB"
[ -f package.json ] || npm init -y >/dev/null
npm i @fontsource/inter @fontsource/anton @fontsource/ibm-plex-mono @fontsource/manrope @fontsource/caveat @fontsource/dm-serif-display >/dev/null 2>&1
echo "Job ready: $JOB  (copy templates from $SKILL/assets/templates, put images into $JOB/img)"
