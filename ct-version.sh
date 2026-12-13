#!/bin/bash
set -e
APP_DIR="/mnt/user/appdata/coffee-tracker"
cd "$APP_DIR"

case "$1" in
  save)
    MSG="${2:-Manual checkpoint $(date '+%Y-%m-%d %H:%M:%S')}"
    TAG="snap-$(date '+%Y%m%d-%H%M%S')"
    git add -A
    if git diff --cached --quiet; then
      echo "No changes to save since last checkpoint."
    else
      git commit -m "$MSG"
      git tag -a "$TAG" -m "$MSG"
      echo "Saved checkpoint [$TAG]: $MSG"
    fi
    ;;
  list)
    echo "=== Coffee Tracker Version History ==="
    git log --graph --pretty=format:'%C(yellow)%h%Creset %C(cyan)%ad%Creset %C(green)%d%Creset %s' --date=format:'%Y-%m-%d %H:%M' -n 20
    echo ""
    ;;
  diff)
    TARGET="${2:-HEAD~1}"
    git diff "$TARGET" -- index.html server.js
    ;;
  restore)
    if [ -z "$2" ]; then
      echo "Usage: ./ct-version.sh restore <commit-hash-or-tag> [--code-only]"
      exit 1
    fi
    # Always snapshot current broken state first just in case
    git add -A
    git commit -m "Auto-backup before restoring $2" >/dev/null 2>&1 || true

    if [ "$3" == "--code-only" ]; then
      git checkout "$2" -- index.html server.js icon.png
      git commit -m "Restored app code only from $2" >/dev/null 2>&1 || true
      echo "Restored index.html & server.js from $2 (kept current coffee-data.json & caffeine-data.json)."
    else
      git checkout "$2" -- .
      git commit -m "Full restore (code + data) from $2" >/dev/null 2>&1 || true
      echo "Full restore completed from $2."
    fi
    ;;
  *)
    echo "Coffee Tracker Version Manager"
    echo "Commands:"
    echo "  ./ct-version.sh save \"Description of change\"   - Snapshot current app & data before editing"
    echo "  ./ct-version.sh list                           - Show version history, timestamps, and tags"
    echo "  ./ct-version.sh diff [commit/tag]              - Show code changes against a previous version"
    echo "  ./ct-version.sh restore <commit/tag>           - Full restore (code + JSON data)"
    echo "  ./ct-version.sh restore <commit/tag> --code-only - Restore UI/server code while keeping latest coffee entries"
    ;;
esac
