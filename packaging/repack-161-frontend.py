#!/usr/bin/env python3
"""Apply ThunderAss's frontend changes to the unsigned 161.0-1 build."""

import hashlib
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import zipfile


ROOT = Path(__file__).resolve().parents[1]
CHROME = "chrome/messenger/content/messenger/"
L10N = "localization/en-US/messenger/"
BASE = "mail/base/content/"
PREFS = "mail/components/preferences/"
BASE_SHA256 = "648507f2f1de5bf9f5a7191be813603599c213443bb01ddec91112e25010591a"


def source(path):
    return (ROOT / path).read_text(encoding="utf-8")


def section(text, start, end):
    first = text.index(start)
    last = text.index(end, first + len(start)) + len(end)
    return text[first:last]


def replace_section(text, start, end, replacement):
    previous = section(text, start, end)
    if text.count(previous) != 1:
        raise ValueError(f"Expected one section starting at {start!r}")
    return text.replace(previous, replacement)


def update_preferences(text, src, names):
    for name in names:
        pattern = re.compile(rf'^pref\("{re.escape(name)}", .*?\);$', re.MULTILINE)
        (line,) = pattern.findall(src)
        text, count = pattern.subn(lambda _: line, text)
        if count == 0:
            text += f"\n{line}\n"
        elif count != 1:
            raise ValueError(f"Expected at most one {name} preference")
    return text


def patch_omni(path):
    replacements = {
        CHROME + name: source(BASE + name)
        for name in ("aboutDialog.js", "mailCore.js", "messenger.js")
    }
    replacements.update({
        "chrome/comm/content/communicator/utilityOverlay.js": source(BASE + "utilityOverlay.js"),
        CHROME + "preferences/general.js": source(PREFS + "general.js"),
        L10N + "aboutDialog.ftl": source("mail/locales/en-US/messenger/aboutDialog.ftl"),
        L10N + "preferences/preferences.ftl": source(
            "mail/locales/en-US/messenger/preferences/preferences.ftl"
        ),
        "modules/MessengerContentHandler.sys.mjs": source(
            "mail/components/MessengerContentHandler.sys.mjs"
        ),
    })

    with zipfile.ZipFile(path) as old, zipfile.ZipFile(path.with_suffix(".new"), "w") as new:
        about = old.read(CHROME + "aboutDialog.xhtml").decode()
        about_source = source(BASE + "aboutDialog.xhtml")
        start, end = '    <xul:vbox id="bottomBox">', "    </xul:vbox>"
        about = replace_section(about, start, end, section(about_source, start, end))
        start = '            <div class="text-blurb" id="communityExperimentalDesc"'
        end = '          </div>\n        </xul:vbox>'
        project = section(about_source, '          <div class="text-blurb" id="communityDesc"', end)
        replacements[CHROME + "aboutDialog.xhtml"] = replace_section(
            about, start, end, "          </xul:vbox>\n" + project
        )

        messenger = old.read(CHROME + "messenger.xhtml").decode()
        start, end = '<menu id="helpMenu"', "      </menu>"
        menu = section(source(BASE + "helpMenu.inc.xhtml"), start, end)
        menu = menu.replace("#ifndef XP_MACOSX\n", "").replace("#endif\n", "")
        messenger = replace_section(messenger, start, end, menu)
        start, end = '    <panelview id="appMenu-helpView"', "    </panelview>"
        panel = section(
            source("mail/components/customizableui/content/panelUI.inc.xhtml"), start, end
        )
        replacements[CHROME + "messenger.xhtml"] = replace_section(
            messenger, start, end, panel
        )

        settings_path = CHROME + "preferences/preferences.xhtml"
        settings = old.read(settings_path).decode()
        anchor = '      <hbox id="searchIntegrationContainer">'
        checkbox = section(
            source(PREFS + "general.inc.xhtml"),
            '      <hbox align="start">\n        <checkbox id="thunderassStartWithSystem"',
            "      </hbox>\n",
        )
        if settings.count(anchor) != 1:
            raise ValueError("Expected one System Integration anchor")
        replacements[settings_path] = settings.replace(anchor, checkbox + anchor)

        for packaged, original, names in (
            (
                "all-thunderbird.js",
                "mail/app/profile/all-thunderbird.js",
                ("app.releaseNotesURL", "app.feedback.baseURL", "mail.thunderass.projectURL"),
            ),
            (
                "thunderbird-branding.js",
                "mail/branding/nightly/pref/thunderbird-branding.js",
                ("app.update.url.manual", "app.update.url.details", "app.vendorURL"),
            ),
        ):
            entry = f"defaults/pref/{packaged}"
            replacements[entry] = update_preferences(old.read(entry).decode(), source(original), names)

        missing = replacements.keys() - set(old.namelist())
        if missing:
            raise ValueError(f"Missing archive entries: {sorted(missing)}")
        for item in old.infolist():
            contents = replacements.get(item.filename)
            new.writestr(item, old.read(item) if contents is None else contents.encode())
    path.with_suffix(".new").replace(path)


def main(base, output):
    if output.exists():
        raise FileExistsError(output)
    with base.open("rb") as stream:
        if hashlib.file_digest(stream, "sha256").hexdigest() != BASE_SHA256:
            raise ValueError("Expected the original ThunderAss 161.0-1 archive")
    with tempfile.TemporaryDirectory(prefix="thunderass-repack-") as stage:
        subprocess.run(["tar", "-xf", base, "-C", stage], check=True)
        patch_omni(Path(stage) / "thunderbird/omni.ja")
        subprocess.run(
            ["tar", "--sort=name", "-cJf", output, "-C", stage, "thunderbird"],
            check=True,
        )


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("Usage: repack-161-frontend.py BASE_ARCHIVE NEW_ARCHIVE")
    main(Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve())
