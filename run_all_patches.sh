#!/bin/sh
# Run from the site root, after generate.py (if generate.py is run at all).
set -e
for f in apply_dec21_video_fb.py apply_dec22_unions.py apply_dec22b_dewanganj.py apply_dec22c_islampur.py apply_dec22d_rest.py; do
  python3 "$f"
done
node --check app-bn.js && node --check app-en.js && echo "patches OK"

