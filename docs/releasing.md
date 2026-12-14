# Releasing signed versions

The AUR package `thunderass-bin` downloads the prebuilt archive from the GitHub
release and checks its detached signature against `validpgpkeys` in
`packaging/aur/PKGBUILD`. A missing or wrong signature stops the build.

The release key belongs to the maintainer. Agents and scripts never create,
read, copy or use the private key or its passphrase; they only use the public
fingerprint.

- Fingerprint: `<FULL_FINGERPRINT>`
- Public key: `KEYS.asc` at the top of this repository, on GitHub
  (`https://github.com/TheAssFoundation.gpg`) and on `keys.openpgp.org`.

## Each release (maintainer)

```sh
ver=161.0 rel=2 tag="v$ver-$rel"
bin="thunderass-$ver-$rel-linux-x86_64.tar.xz"
git tag -s "$tag" -m "ThunderAss $ver-$rel" && git push origin "$tag"
gh release create "$tag" --verify-tag "$bin"         # or upload to an existing release
sha256sum "$bin"                                     # into sha256sums[0] of the PKGBUILD
gpg --local-user <FULL_FINGERPRINT> --armor --detach-sign "$bin"
gpg --verify "$bin.asc" "$bin"
gh release upload "$tag" "$bin.asc"
```

The current release `v161.0-2` can be signed the same way without a new tag:
sign its archive and upload the `.asc`. The tag-pinned files (launcher, desktop
entry, policies, icons) keep their sha256 checksums.

## Checks before publishing to the AUR

```sh
cd packaging/aur
gpg --import ../../KEYS.asc
makepkg --verifysource -f                              # must pass
GNUPGHOME="$(mktemp -d)" makepkg --verifysource -f     # must FAIL: key not known
makepkg --printsrcinfo > .SRCINFO
```

Publishing to the AUR is done by the maintainer with the AUR SSH key.
