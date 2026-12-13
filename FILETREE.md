# Fork files

This lists the fork changes; the rest of the Thunderbird tree is upstream.

```text
thunderbird-ass/
├── README.md                                  Fork usage and upstream build links
├── LICENSE                                    Mozilla Public License 2.0 text
├── SESSION.md                                 Build checkpoint and validation pending
├── FILETREE.md                                Map of fork changes
├── branding/icon-studies.html                  Three ThunderAss concepts at app and tray sizes
├── packaging/
│   ├── aur/
│   │   ├── .SRCINFO                           Arch User Repository package metadata
│   │   └── PKGBUILD                           AUR recipe for the prebuilt ThunderAss release
│   ├── build-packages.sh                      Produces Arch, Debian, and RPM packages from one build
│   ├── install.sh                             Dispatches local packages to native package managers
│   ├── nfpm.yaml                              Package contents and distribution dependencies
│   ├── policies.json                          Leaves upgrades to the package manager
│   ├── repack-161-frontend.py                  Builds the patched frontend on the unsigned 161.0-1 release
│   ├── thunderass                             Launches with a separate ThunderAss profile
│   └── thunderass.desktop                     KDE and other desktop launchers
├── dist-local/                                Locally built packages (not tracked)
└── mail/
    ├── app/profile/all-thunderbird.js         Linux minimize-on-close default
    └── base/
        ├── content/
        │   ├── closeToTray.mjs                Last-window close handler
        │   ├── messenger.js                   Background startup for main mail windows
        │   └── messenger.xhtml                Main window loads the close handler
        ├── jar.mn                             Includes the handler on GTK builds
        └── test/browser/
            ├── browser2.toml                  Registers the Linux regression test
            ├── browser_minimizeOnClose.js     Checks tray-hide, fallback, restore and opt-out
            └── browser_startInTray.js         Updates the Windows startup test hook
```

`mail/locales/en-US/messenger/menubar.ftl` labels the tray's Open action.
`mail/branding/nightly/` defines the ThunderAss display name and localized brand strings.
`mail/branding/nightly/content/about-logo.svg` is the Cape Mail master; the
`default*.png` files serve Linux app, notification, and tray sizes.
`mail/modules/MailUtils.sys.mjs` restores the hidden window before opening mail
from a desktop alert.
`mailnews/base/public/nsIMessengerOSIntegration.idl` exposes Linux tray
availability and `mailnews/mailnews.js` enables the Linux tray icon by default.
Under `rust/sys_tray/src/`, `actions.rs` restores the window on the
main thread, `linux/mod.rs` adds the Open menu item, and `linux/system_tray.rs`
handles activation and watcher state.
