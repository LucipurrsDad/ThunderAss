# ThunderAss

An independently maintained Linux mail client based on Thunderbird 161.0.

## What ThunderAss adds

- **Close to tray:** **×** hides the last mail window while mail checking and
  notifications continue. Click the tray icon or choose **Open** to restore it.
  **Quit** exits. Without an available tray, **×** minimizes to the taskbar.
- **Notification clicks:** Opening a new-mail notification restores the hidden
  window and selects the message.
- **Start with the system:** In **Settings → General → System Integration**,
  enable **Start ThunderAss in the tray when I sign in**. This creates a
  per-user XDG Autostart entry. Run `thunderass -silent` to start in the tray
  on demand.
- **Wayland restore:** Normal windows refresh their geometry after a tray
  restore to keep click targets aligned.
- **Cape Mail branding:** App and tray icons drawn from the ASSMAN relief in
  ASSCOIN.

## Linux packages (x86-64)

| Distribution | Package | Installer |
| --- | --- | --- |
| Arch and CachyOS | [`thunderass-bin` (AUR)](https://aur.archlinux.org/packages/thunderass-bin) or `.pkg.tar.zst` | AUR helper or `pacman -U` |
| Debian and Ubuntu | `.deb` | `apt-get install` |
| Fedora and compatible RPM systems | `.rpm` | DNF, or RPM if DNF is unavailable |
| Fedora Atomic | `.rpm` | `rpm-ostree install`, active after the next boot |

Run `./packaging/install.sh [--dry-run] PATH_TO_PACKAGE`. The native package
installs `thunderass` and uses a separate profile at
`~/.config/thunderass/default`. Fedora Atomic installs stage without rebooting.

### Verifying releases

From the first signed release on, the release archive
`thunderass-<version>-linux-x86_64.tar.xz` has a detached signature (`.asc`)
made with the TheAssFoundation release key, fingerprint
`<FULL_FINGERPRINT>`. The public key is [`KEYS.asc`](KEYS.asc), also at
`https://github.com/TheAssFoundation.gpg` and on `keys.openpgp.org`. Compare
the fingerprint from two of those places, then:

```sh
gpg --import KEYS.asc
gpg --verify thunderass-161.0-2-linux-x86_64.tar.xz.asc thunderass-161.0-2-linux-x86_64.tar.xz
```

The AUR package `thunderass-bin` checks this signature when it builds. Release
tags are signed too (`git verify-tag v161.0-2`).

## Source and credits

- **Mail client:** [Thunderbird contributors and MZLA Technologies](https://github.com/thunderbird/thunderbird-desktop/tree/THUNDERBIRD_161_0_RELEASE).
- **Platform:** [Mozilla and the Gecko contributors](https://github.com/mozilla-firefox/firefox/tree/FIREFOX_161_0_BUILD1).
- **ThunderAss changes and Cape Mail branding:** This project and the ASSMAN
  team.

ThunderAss is independently maintained and is not affiliated with or endorsed
by Thunderbird, MZLA, or Mozilla. See [AUTHORS](AUTHORS) for upstream credit.
Source covered by the Mozilla Public License is available under
[MPL 2.0](LICENSE). Third-party code and assets retain their own licenses and
notices. The application also includes notices at `about:license`.

To build, check out Gecko at `FIREFOX_161_0_BUILD1`, place this repository
in `comm/`, and use `ac_add_options --enable-project=comm/mail` in `mozconfig`.
Run `./mach build` and `./mach package`. Use
`./packaging/build-packages.sh THUNDERASS.tar.xz RELEASE_NUMBER NEW_OUTPUT_DIRECTORY`
with [nFPM](https://nfpm.goreleaser.com/) to make all three native packages.
For the 161.0-2 frontend release, `packaging/repack-161-frontend.py` also
builds the updated application archive from the unsigned ThunderAss 161.0-1
build, whose checksum is pinned in the script.
