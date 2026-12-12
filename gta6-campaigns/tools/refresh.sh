#!/usr/bin/env bash
# Re-scan the Content Rewards GTA VI hub and every campaign it lists.
# Usage: tools/refresh.sh [output_dir]   (needs network access to contentrewards.com)
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
out="${1:-$(mktemp -d)}"; mkdir -p "$out/camp"
stamp="$(date -u +%Y-%m-%d)"
curl -sfL --max-time 30 -o "$out/hub.html" https://contentrewards.com/c/discover/gtavi
grep -o '/c/campaigns/[0-9a-f-]\{36\}' "$out/hub.html" | sort -u > "$out/ids.txt"
echo "campaigns on hub: $(wc -l < "$out/ids.txt")"
while read -r p; do
  curl -sfL --max-time 30 -o "$out/camp/${p##*/}.md" "https://contentrewards.com$p.md" || echo "failed: $p" >&2
done < "$out/ids.txt"
python3 -I "$here/parse_campaigns.py" "$out/camp" "$here/../data/campaigns-$stamp.json"
echo "saved data/campaigns-$stamp.json"
