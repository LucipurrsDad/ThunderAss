# Session

**Stage:** Thunderbird 161.0 source fork; Linux behavior patched, full build and
desktop verification pending.

**Done:** Based the fork on `THUNDERBIRD_161_0_RELEASE` (`a6a95fa`). Added
minimize-on-close for Linux's last mail window, opt-in minimized startup, and a
browser regression test. The native Thunderbird and its existing user service
are still the installed mail client.

**Checks:** JavaScript syntax and browser manifest checks passed. Ten isolated
cases passed with mocked Gecko and window APIs. The browser regression test and
real mail notification still need a built fork.

**Next:** With approval for the source build, stage Firefox
`FIREFOX_161_0_BUILD1` with a full `comm/` checkout on the disk-backed workspace.
Build and run the browser test and KDE Wayland checks with a separate profile.
Only then package and switch over, preserving the current mail profile and a
rollback path.
