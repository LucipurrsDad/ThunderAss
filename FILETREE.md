# Fork files

This lists the fork changes; the rest of the Thunderbird tree is upstream.

```text
thunderbird-ass/
├── README.md                                  Fork usage and upstream build links
├── SESSION.md                                 Build checkpoint and validation pending
├── FILETREE.md                                Map of fork changes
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
            ├── browser_minimizeOnClose.js     Checks last-window minimize and opt-out
            └── browser_startInTray.js         Updates the Windows startup test hook
```
