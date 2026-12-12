/* This Source Code Form is subject to the terms of the Mozilla Public
 * License, v. 2.0. If a copy of the MPL was not distributed with this
 * file, you can obtain one at http://mozilla.org/MPL/2.0/. */

import { AppConstants } from "resource://gre/modules/AppConstants.sys.mjs";

window.addEventListener("close", event => {
  const linux = AppConstants.platform == "linux";
  const pref = linux ? "mail.linux.minimizeOnClose" : "mail.closeToTray";
  if (!Services.prefs.getBoolPref(pref, false)) {
    return;
  }

  // Other three-pane windows can close without stopping the mail session.
  if (Array.from(Services.wm.getEnumerator("mail:3pane")).length > 1) {
    return;
  }

  event.preventDefault();

  if (linux) {
    // Let the toolbar command or native close event finish before unmapping GTK.
    window.setTimeout(() => window.gMailInit._putInLinuxTray(), 0);
    return;
  }

  const baseWindow = window.docShell.treeOwner.QueryInterface(Ci.nsIBaseWindow);
  Cc["@mozilla.org/messenger/osintegration;1"]
    .getService(Ci.nsIMessengerWindowsIntegration)
    .hideWindow(baseWindow);
});
