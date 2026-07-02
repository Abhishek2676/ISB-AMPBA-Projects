#!/usr/bin/env bash
# Run this from inside the extracted ISB_AMPBA_Projects folder.
# Prerequisite: create an empty repo on GitHub first (e.g. "ISB-AMPBA-Projects")
# under https://github.com/Abhishek2676 — do NOT initialize it with a README.

set -e

REPO_NAME="ISB-AMPBA-Projects"   # change if you named it differently
GITHUB_USER="Abhishek2676"

git init
git add .
git commit -m "Initial commit: ISB AMPBA projects (Foundation Term - Term 5)"
git branch -M main
git remote add origin "https://github.com/${GITHUB_USER}/${REPO_NAME}.git"
git push -u origin main

echo ""
echo "Done. A couple of things worth checking once it's live:"
echo "1. GitHub will warn (not block) on files over 50MB — you have two"
echo "   ~39MB sarimax_final_model.pkl files. If you'd rather not track"
echo "   large binaries in git history, remove them or set up Git LFS:"
echo "   https://git-lfs.com"
echo "2. Double check Project 25's employees.json / Tickets.jsx mock emails"
echo "   before making the repo public (see README note in that project)."
