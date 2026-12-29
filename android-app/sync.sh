#!/bin/bash
# Copy the EtaQuotes web app (shell + bundled quote data, works offline;
# content updates ship via etaquotes.vercel.app data files in a later round)
# into www/, then sync into the Android project.
set -e
cd "$(dirname "$0")"
rm -rf www
mkdir -p www
cp ../app/index.html ../app/privacy.html ../app/terms.html ../app/delete-data.html ../app/about.html ../app/robots.txt ../app/manifest.webmanifest ../app/sw.js ../app/icon.svg ../app/app-ads.txt www/
cp -r ../app/data www/
./node_modules/.bin/cap sync android
