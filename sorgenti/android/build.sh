#!/bin/sh
# Debian/Ubuntu: apt install aapt apksigner zipalign dalvik-exchange libandroid-23-java
# Uso: CHIAVE=/percorso/chiave.jks PASSWORD=... ./build.sh   (prima: python3 ../build.py)
set -e; cd "$(dirname "$0")"
J=/usr/lib/android-sdk/platforms/android-23/android.jar
rm -rf out; mkdir -p out/c
javac -nowarn --release 8 -cp $J -d out/c src/it/granpasticcio/app/*.java
dalvik-exchange --dex --min-sdk-version=24 --output=out/classes.dex out/c
aapt package -f -0 arsc -M AndroidManifest.xml -S res -A assets -I $J -F out/u.apk
(cd out && aapt add u.apk classes.dex)
zipalign -f 4 out/u.apk out/a.apk
apksigner sign --ks "$CHIAVE" --ks-pass "pass:$PASSWORD" --v4-signing-enabled false --out ../../Il_gran_pasticcio.apk out/a.apk
