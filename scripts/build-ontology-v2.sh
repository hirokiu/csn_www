#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
jar=${WIDOCO_JAR:?Set WIDOCO_JAR to the official v1.4.26 JDK 17 jar}
echo "6cb1efc20c213206bb2bcf0591a8c73c16c64765acb8ad411225e619b5d77b66  $jar" | shasum -a 256 -c -
dest=htdocs/ontology/v2
stage=$(mktemp -d)
trap 'rm -rf "$stage"' EXIT
# LODE expects a ja.xml even when falling back to English UI labels.
python3 - "$jar" "$stage/widoco.jar" <<'PY'
import sys,shutil,zipfile
shutil.copyfile(*sys.argv[1:])
with zipfile.ZipFile(sys.argv[2],'a') as jar:
    if 'lode/ja.xml' not in jar.namelist():
        jar.writestr('lode/ja.xml',jar.read('lode/en.xml'))
PY
java -Djava.awt.headless=true -jar "$stage/widoco.jar" -ontFile "$dest/jp-earthquake.ttl" -outFolder "$stage/docs" -confFile ontology-docs/v2.properties -rewriteAll -lang ja-en -includeAnnotationProperties -webVowl -noPlaceHolderText
for f in index-en.html index-ja.html webvowl/data/ontology.json; do test -s "$stage/docs/$f"; done
python3 scripts/format-ontology-v2.py "$stage/docs"
cp ontology-docs/index.html "$stage/docs/"
mkdir -p "$dest/docs"
cp -R "$stage/docs/." "$dest/docs/"
