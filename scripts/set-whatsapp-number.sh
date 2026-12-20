#!/usr/bin/env bash
# Points every WhatsApp button and contact link on the live pages at one number.
# Usage: scripts/set-whatsapp-number.sh 9198XXXXXXXX
#   (country code + number, digits only, e.g. 919876543210)
# It replaces the current number or the placeholder, whichever is there.
set -euo pipefail
new="${1:-}"
if [[ ! "$new" =~ ^91[6-9][0-9]{9}$ ]]; then
  echo "Give the new number as 91 followed by 10 digits, e.g. 919876543210" >&2
  exit 1
fi
pretty="+91 ${new:2:5} ${new:7:5}"
cd "$(dirname "$0")/.."
files=(engineering-site/index.html engineering-site/page.html engineering-products/index.html engineering-products/page.html)
for f in "${files[@]}"; do
  sed -i \
    -e "s/919995110466/$new/g" -e "s/+91 99951 10466/$pretty/g" \
    -e "s/910000000000/$new/g" -e "s/+91 00000 00000/$pretty/g" \
    "$f"
done
echo "WhatsApp links now go to $pretty in: ${files[*]}"
grep -c "wa.me/$new" "${files[@]}"
