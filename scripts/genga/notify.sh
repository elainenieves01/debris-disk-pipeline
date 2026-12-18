#!/usr/bin/env bash
# Push a notification to the ntfy topic the pipeline already uses (notify.ntfy_topic in
# the configs). Usage: notify.sh "<title>" "<message>"
# Topic URL comes from $NTFY_TOPIC, else the first line of ntfy_topic next to this script.
# Never fails the calling job: compute nodes may have no internet access.
title="${1:-GENGA}"
msg="${2:-}"
topic="${NTFY_TOPIC:-}"
[[ -z $topic && -f "$(dirname "$0")/ntfy_topic" ]] && topic="$(head -n1 "$(dirname "$0")/ntfy_topic")"
[[ -z $topic ]] && { echo "notify: no topic set" >&2; exit 0; }
curl -fsS -m 15 -H "Title: $title" -d "$msg" "$topic" > /dev/null \
    || echo "notify: could not reach $topic" >&2
exit 0
