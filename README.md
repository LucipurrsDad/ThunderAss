# ThunderAss

An independent Thunderbird source fork based on `THUNDERBIRD_161_0_RELEASE`.
The source repository is [ThunderAss](https://github.com/LucipurrsDad/ThunderAss).
Native packages install the
`thunderass` command.
Its Linux change keeps Thunderbird checking mail when the last main mail window
is closed: **×** hides it in the system tray. Click the tray icon or choose
**Open** to bring it back. **Quit** still exits. If the tray is unavailable, the
window minimizes to the taskbar instead. Set
`mail.linux.minimizeOnClose` to `false` in the Config Editor to disable this.

For a login launch, set `THUNDERBIRD_ASS_START_MINIMIZED=1` in the launcher
environment. Initial account setup opens normally. On Linux the background
launch requests the tray or taskbar fallback after the first paint.

## Linux packages

Use the matching package for x86-64:

| Distribution | Package | Installer |
| --- | --- | --- |
| Arch and CachyOS | `.pkg.tar.zst` | `pacman -U` |
| Debian and Ubuntu | `.deb` | `apt-get install` |
| Fedora and compatible RPM systems | `.rpm` | DNF, or RPM if DNF is unavailable |
| Fedora Atomic / rpm-ostree hosts | `.rpm` | `rpm-ostree install`, active after the next boot |

Run `./packaging/install.sh [--dry-run] PATH_TO_PACKAGE`. The native package
installs `thunderass` and its desktop icons. It uses its own profile under
`~/.config/thunderass/default`. It does not remove Thunderbird or migrate an
existing profile. Fedora Atomic staging does not reboot the host; the RPM-only
fallback requires the runtime dependencies to be installed already.

After `./mach package`, build all three formats from the same x86-64 archive
with [nFPM](https://nfpm.goreleaser.com/):

```sh
./packaging/build-packages.sh PATH_TO_THUNDERASS.tar.xz 1 dist-local/native-161.0-1
```

Use a new positive release number for each packaging revision of the same
application version. The output directory contains the three packages and
`SHA256SUMS`. Install packages from a trusted source; the helper does not change
package signature policies.

## Building the fork

Use a Linux build workspace on disk. Check out Firefox at `FIREFOX_161_0_BUILD1`
and put a full checkout of this fork in its `comm/` directory (disable sparse
checkout in the development clone before using it as a build tree). Follow the
upstream build instructions below. A Linux `mozconfig` needs
`ac_add_options --enable-project=comm/mail`.

Validate with `./mach mochitest comm/mail/base/test/browser/browser_minimizeOnClose.js`
and a KDE Wayland session using a separate profile. Test login startup, closing
with **×**, restoring from the tray, receiving an alert from another
account while minimized, and intentional quit before replacing an installed
client. Rebase onto supported Thunderbird releases for security updates.

## Upstream Thunderbird

Thunderbird is a powerful and customizable open source email client with many users. It is based on the same platform that Firefox uses.

## Getting Started
This README will try and give you the basics that you need to get started, more comprehensive documentation is available on the [Thunderbird Developer Website](https://developer.thunderbird.net).

We also have documentation from this repository in a rendered version at [Thunderbird Source Tree Documentation](https://source-docs.thunderbird.net/en/latest/).

### Mozilla Code Base
Thunderbird is built on the Mozilla platform, the same base that Firefox is built from. As such, the two projects share a lot of code and much of the documentation for one will apply to the other.

In order to be able to build Thunderbird - you will need the [Firefox repository](https://github.com/mozilla-firefox/firefox) as well as the [Thunderbird repository](https://github.com/thunderbird/thunderbird-desktop) (where this README lives). Check out our [Getting Started documentation](https://developer.thunderbird.net/thunderbird-development/getting-started) for instructions on how and where to get the source code.

### Firefox vs Thunderbird Source Code
The Firefox repository contains the Firefox codebase and all of the platform code. The Thunderbird repository is added as a subdirectory "comm/" under Firefox. This contains the code for Thunderbird.

## Building Thunderbird
Follow the [Building Thunderbird guide](https://developer.thunderbird.net/thunderbird-development/building-thunderbird) to get set up and build Thunderbird.

## Contributing

### Getting Plugged into the Community
We have a complete listing of the ways in which you can get involved with Thunderbird [on our website](https://thunderbird.net/participate). Below are some quick references from that page that you can use if you are looking to contribute to Thunderbird core right away.

#### Mailing Lists
If you want to participate in discussions about Thunderbird development, there are two main mailing lists you want to join.

1. [**Thunderbird Planning**](https://thunderbird.topicbox.com/groups/planning)**:** This moderated mailing list is for higher level topics like: the future of Thunderbird, potential features, and changes that you would like to see happen. It is also used to discuss a variety of broader issues around community and governance of the project.
2. [**Thunderbird Developers**](https://thunderbird.topicbox.com/groups/developers)**:** A moderated mailing list for discussing engineering plans for Thunderbird. It is a place where you can raise questions and ideas for core Thunderbird development.

#### Matrix Chat
If you want to ask questions about how to hack on Thunderbird, the Matrix room you want to join is [\#maildev:mozilla.org](https://matrix.to/#/#maildev:mozilla.org?web-instance%5Belement.io%5D=chat.mozilla.org).

### Report a Bug and Request Features
Thunderbird uses [Bugzilla](https://bugzilla.mozilla.org/enter_bug.cgi?product=Thunderbird) for reporting and tracking bugs. If you want to become a contributor to Thunderbird, you will need an account on Bugzilla.

Feature requests should be submitted to [Mozilla Connect](https://connect.mozilla.org/).

### Fixing a Bug and Submitting Patches
See [Fixing a Bug in the developer documentation](https://developer.thunderbird.net/thunderbird-development/fixing-a-bug).
