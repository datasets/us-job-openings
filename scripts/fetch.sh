#!/usr/bin/env bash
# Download the BLS JOLTS (Job Openings and Labor Turnover Survey) files into archive/.
# download.bls.gov refuses browser-like and anonymous User-Agents; one naming the project with a contact works.
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p archive
UA="datahub-research (contact: https://datahub.io)"
for f in jt.series jt.industry jt.footnote jt.data.2.JobOpenings jt.data.3.Hires jt.data.4.TotalSeparations \
         jt.data.5.Quits jt.data.6.LayoffsDischarges jt.data.8.UnemployedPerJobOpeningRatio; do
  curl -sSf --retry 3 -A "$UA" -o "archive/$f" "https://download.bls.gov/pub/time.series/jt/$f"
done
