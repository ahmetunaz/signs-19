#!/bin/zsh
# Build the site and put it online (Cloudflare Workers, free plan): https://signs-19.ahmetunaz.workers.dev
# Then tell Bing and the other IndexNow search engines that the pages changed.
# Needs a login once:  cd host && npx wrangler login
set -e
cd "$(dirname "$0")/.."
/opt/homebrew/bin/python3 -I build.py      # stops if a number in the text differs from the computed one
(
  cd host
  export WRANGLER_SEND_METRICS=false WRANGLER_HIDE_BANNER=true
  npx wrangler whoami >/dev/null 2>&1 || { echo "Not logged in. Run: cd host && npx wrangler login"; exit 1; }
  npx wrangler deploy
)
sleep 5
/opt/homebrew/bin/python3 -I scripts/indexnow.py
