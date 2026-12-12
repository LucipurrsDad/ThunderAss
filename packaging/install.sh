#!/bin/sh
set -eu

dry_run=false
if [ "${1:-}" = "--dry-run" ]; then
    dry_run=true
    shift
fi
if [ "$#" -ne 1 ] || [ ! -f "$1" ]; then
    printf 'Usage: %s [--dry-run] THUNDERASS_PACKAGE\n' "$0" >&2
    exit 2
fi

package=$(realpath -- "$1")
case "$package" in
    *.pkg.tar.zst) set -- pacman -U -- "$package" ;;
    *.deb) set -- apt-get install "$package" ;;
    *.rpm)
        if [ -e /run/ostree-booted ]; then
            set -- rpm-ostree install "$package"
        elif command -v dnf >/dev/null 2>&1; then
            set -- dnf install "$package"
        else
            set -- rpm -U "$package"
        fi
        ;;
    *)
        printf 'Expected a ThunderAss .pkg.tar.zst, .deb, or .rpm package.\n' >&2
        exit 2
        ;;
esac

if [ "$dry_run" = true ]; then
    printf '%s\n' "$@"
    exit 0
fi
if ! command -v "$1" >/dev/null 2>&1; then
    printf 'This package requires %s. Use the package for your distribution.\n' "$1" >&2
    exit 1
fi
if [ "$1" = rpm-ostree ]; then
    printf 'This installation will be staged for the next boot.\n'
fi
if [ "$(id -u)" -ne 0 ]; then
    set -- sudo "$@"
fi
exec "$@"
