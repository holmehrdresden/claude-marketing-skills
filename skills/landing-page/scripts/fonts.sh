#!/usr/bin/env bash
# Self-hosts Google/Open fonts for a landing page (no request to Google = no GDPR issue).
# Usage: bash fonts.sh <job-dir> <family:weights> [<family:weights> ...]
#   bash fonts.sh ./job "archivo:700,800" "inter:400,600"
# Family = @fontsource package name (lowercase, dashes). Writes <job>/fonts/*.woff2 and <job>/fonts.css.
set -e
JOB="$1"; shift
mkdir -p "$JOB/fonts" "$JOB/.fontcache"
cd "$JOB/.fontcache"
[ -f package.json ] || echo '{"name":"fontcache","private":true}' > package.json
: > ../fonts.css
for spec in "$@"; do
  fam="${spec%%:*}"; weights="${spec#*:}"
  npm i "@fontsource/$fam" >/dev/null 2>&1 || { echo "font not found: $fam"; continue; }
  name=$(node -e "try{console.log(require('@fontsource/$fam/package.json').name)}catch(e){console.log('')}")
  css_family=$(grep -m1 -o "font-family: '[^']*'" "node_modules/@fontsource/$fam/index.css" | sed "s/font-family: '//;s/'//")
  for w in ${weights//,/ }; do
    src="node_modules/@fontsource/$fam/files/$fam-latin-$w-normal.woff2"
    ext="node_modules/@fontsource/$fam/files/$fam-latin-ext-$w-normal.woff2"
    if [ -f "$src" ]; then
      cp "$src" "../fonts/$fam-$w.woff2"
      echo "@font-face{font-family:\"$css_family\";font-style:normal;font-weight:$w;font-display:swap;src:url(fonts/$fam-$w.woff2) format(\"woff2\")}" >> ../fonts.css
      [ -f "$ext" ] && cp "$ext" "../fonts/$fam-ext-$w.woff2" && echo "@font-face{font-family:\"$css_family\";font-style:normal;font-weight:$w;font-display:swap;src:url(fonts/$fam-ext-$w.woff2) format(\"woff2\");unicode-range:U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+0304,U+0308,U+0329,U+1D00-1DBF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0,U+2113,U+2C60-2C7F,U+A720-A7FF}" >> ../fonts.css
    else echo "missing weight $w for $fam"; fi
  done
  echo "ok: $css_family ($weights)"
done
echo "Paste or @import $JOB/fonts.css into brand.css. Latin covers German umlauts and ß."
