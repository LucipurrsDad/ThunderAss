#!/bin/sh
set -eu
export LC_ALL=C

if [ "$#" -ne 3 ] || [ ! -f "$1" ]; then
    printf 'Usage: %s THUNDERASS.tar.xz RELEASE_NUMBER NEW_OUTPUT_DIRECTORY\n' "$0" >&2
    exit 2
fi
case "$2" in
    ''|*[!0-9]*|0*) printf 'Release number must be a positive integer.\n' >&2; exit 2 ;;
esac
archive=$(realpath -- "$1")
output=$(realpath -m -- "$3")
scripts=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
if [ -e "$output" ] || [ -L "$output" ]; then
    printf 'Output already exists: %s\n' "$output" >&2
    exit 1
fi
if ! command -v nfpm >/dev/null 2>&1; then
    printf 'nFPM is required to build the three packages.\n' >&2
    exit 1
fi

stage=$(mktemp -d "${TMPDIR:-/tmp}/thunderass-packages.XXXXXX")
publish=
cleanup() {
    rm -rf -- "$stage"
    if [ -n "$publish" ]; then
        rm -rf -- "$publish"
    fi
}
trap cleanup EXIT
trap 'exit 1' HUP INT TERM
mkdir -p -- "$stage/root/usr/lib" "$stage/root/usr/bin" "$stage/root/usr/share/applications" "$stage/out"
tar --no-same-owner -xf "$archive" -C "$stage"
test -x "$stage/thunderbird/thunderbird"
THUNDERASS_VERSION=$(sed -n 's/^Version=//p' "$stage/thunderbird/application.ini")
case "$THUNDERASS_VERSION" in
    ''|[!0-9]*|*[!0-9.]*) printf 'Invalid version in application.ini.\n' >&2; exit 1 ;;
esac
THUNDERASS_RELEASE=$2
export THUNDERASS_VERSION THUNDERASS_RELEASE
assert_arch=$(readelf -h "$stage/thunderbird/thunderbird")
printf '%s\n' "$assert_arch" | grep -q 'Advanced Micro Devices X86-64'

mv -- "$stage/thunderbird" "$stage/root/usr/lib/thunderass"
install -m 755 -- "$scripts/thunderass" "$stage/root/usr/bin/thunderass"
install -m 644 -- "$scripts/thunderass.desktop" "$stage/root/usr/share/applications/thunderass.desktop"
icons="$stage/root/usr/share/icons/hicolor"
for size in 16 22 24 32 48 64 128 256; do
    install -D -m 644 -- "$stage/root/usr/lib/thunderass/chrome/icons/default/default$size.png" \
        "$icons/${size}x${size}/apps/thunderass.png"
done
branding="$scripts/../mail/branding/nightly"
install -D -m 644 -- "$branding/content/about-logo.svg" "$icons/scalable/apps/thunderass.svg"
install -D -m 644 -- "$branding/TB-symbolic.svg" "$icons/symbolic/apps/thunderass-symbolic.svg"
install -D -m 644 -- "$scripts/policies.json" "$stage/root/usr/lib/thunderass/distribution/policies.json"
cp -- "$scripts/nfpm.yaml" "$stage/nfpm.yaml"

cd "$stage"
for format in archlinux deb rpm; do
    nfpm package --config nfpm.yaml --packager "$format" --target "$stage/out/"
done
cd "$stage/out"
sha256sum -- ./*.pkg.tar.zst ./*.deb ./*.rpm > SHA256SUMS
mkdir -p -- "$(dirname -- "$output")"
publish=$(mktemp -d "$(dirname -- "$output")/.thunderass-publish.XXXXXX")
cp -- ./*.pkg.tar.zst ./*.deb ./*.rpm SHA256SUMS "$publish/"
chmod 755 -- "$publish"
mv -T -n -- "$publish" "$output"
if [ -e "$publish" ]; then
    printf 'Output was created concurrently: %s\n' "$output" >&2
    exit 1
fi
printf 'Packages and checksums: %s\n' "$output"
