#!/usr/bin/env bash
# Run from any directory. The SDK and JDK are supplied by the build host.
set -euo pipefail
cd "$(dirname "$0")/.."
root="$PWD"
sdk="${ANDROID_HOME:-${ANDROID_SDK_ROOT:-}}"
: "${sdk:?Set ANDROID_HOME to your Android SDK directory}"
jar="$sdk/platforms/android-35/android.jar"
tools="$sdk/build-tools/${BUILD_TOOLS_VERSION:-35.0.0}"
if [[ ! -f "$jar" || ! -x "$tools/aapt2" ]]; then
  echo "Install Android API 35 and Build Tools 35.0.0, or set BUILD_TOOLS_VERSION." >&2
  exit 1
fi
export PATH="$tools:${JAVA_HOME:+$JAVA_HOME/bin:}$PATH"
mkdir -p build
out="$(mktemp -d "$root/build/tmp.XXXXXX")"
mkdir -p "$out"/{assets,res/drawable-nodpi,classes,dex}
cp index.html "$out/assets/index.html"
cp android/icon.png "$out/res/drawable-nodpi/thunder.png"

aapt2 compile --dir "$out/res" -o "$out/compiled.zip"
aapt2 link -I "$jar" -A "$out/assets" --manifest android/AndroidManifest.xml \
  -o "$out/shell.apk" "$out/compiled.zip"
javac -encoding UTF-8 --release 8 -classpath "$jar" -d "$out/classes" android/MainActivity.java
d8 --min-api 26 --lib "$jar" --output "$out/dex" "$out"/classes/fun/thunder/lexicon/*.class
(cd "$out/dex" && zip -q -0 "$out/shell.apk" classes.dex)
zipalign -f -p 4 "$out/shell.apk" "$out/aligned.apk"

# Each clone creates its own local signing key. No publisher key is distributed.
(
  umask 077
  mkdir -p .sign
  if [[ ! -e .sign/local.p12 ]]; then
    openssl rand -hex 24 > .sign/pass
    keytool -genkeypair -keyalg RSA -keysize 3072 -alias local -validity 10000 \
      -keystore .sign/local.p12 -storepass:file .sign/pass -dname "CN=Thunder Words Local"
  fi
  apksigner sign --ks .sign/local.p12 --ks-pass file:.sign/pass --v4-signing-enabled false \
    --out "$out/signed.apk" "$out/aligned.apk"
)
apksigner verify --verbose "$out/signed.apk"
zipalign -c 4 "$out/signed.apk"
unzip -p "$out/signed.apk" assets/index.html | cmp index.html -
cp "$out/signed.apk" build/thunder-words.apk
echo "Built build/thunder-words.apk"
