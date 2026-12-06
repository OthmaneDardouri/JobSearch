#!/bin/bash
# Setup script for the Claude Code cloud environment (claude.ai/code).
# Installs what the sweep pipeline needs beyond Python's standard library:
# pdflatex with the packages gen4.py uses, and pdftotext for the page/dash checks.
set -e
export DEBIAN_FRONTEND=noninteractive
sudo apt-get update -qq
sudo apt-get install -y -qq --no-install-recommends \
  texlive-latex-base texlive-latex-recommended texlive-latex-extra \
  texlive-fonts-recommended lmodern \
  texlive-lang-english texlive-lang-italian texlive-lang-german \
  texlive-lang-french texlive-lang-european \
  poppler-utils
python3 --version
pdflatex --version | head -1
pdftotext -v 2>&1 | head -1
