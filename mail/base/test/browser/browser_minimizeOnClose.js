/* This Source Code Form is subject to the terms of the Mozilla Public
 * License, v. 2.0. If a copy of the MPL was not distributed with this
 * file, you can obtain one at http://mozilla.org/MPL/2.0/. */

Services.scriptloader.loadSubScript(
  "chrome://mochikit/content/tests/SimpleTest/MockObjects.js",
  this
);

let trayAvailable = false;

add_setup(() => {
  class MockTrayControl {
    QueryInterface = ChromeUtils.generateQI(["nsIMessengerLinuxTrayControl"]);
    get trayAvailable() {
      return trayAvailable;
    }
    updateUnreadCount() {}
    onExit() {}
    get isInDoNotDisturbMode() {
      return false;
    }
  }
  const integration = new MockObjectRegisterer(
    "@mozilla.org/messenger/osintegration;1",
    MockTrayControl
  );
  integration.register();
  registerCleanupFunction(() => integration.unregister());
});

add_task(async function testLastMailWindowMinimizesWithoutTray() {
  registerCleanupFunction(() => window.restore());

  window.requestWindowClose();
  await TestUtils.waitForCondition(
    () => window.windowState == window.STATE_MINIMIZED,
    "Closing the last mail window should minimize it"
  );
  Assert.ok(!window.closed, "The mail window is still running");
  window.restore();
  await TestUtils.waitForCondition(
    () => window.windowState != window.STATE_MINIMIZED,
    "Restoring the window should leave the minimized state"
  );
});

add_task(async function testLastMailWindowHidesWhenTrayIsAvailable() {
  const restoreTopic = "mail-linux-tray-restore";
  trayAvailable = true;
  try {
    window.requestWindowClose();
    await TestUtils.waitForCondition(
      () => window.gMailInit._linuxTrayWindow,
      "The main window enters the tray"
    );
    Assert.ok(!window.closed, "The mail window is still running");
    Services.obs.notifyObservers(null, restoreTopic);
    Assert.ok(
      !window.gMailInit._linuxTrayWindow,
      "Tray activation clears the hidden window state"
    );
  } finally {
    Services.obs.notifyObservers(null, restoreTopic);
    trayAvailable = false;
  }
});

add_task(async function testMinimizeOnCloseCanBeDisabled() {
  await SpecialPowers.pushPrefEnv({
    set: [["mail.linux.minimizeOnClose", false]],
  });

  const event = new Event("close", { cancelable: true });
  window.dispatchEvent(event);
  Assert.ok(!event.defaultPrevented, "The close request is not intercepted");

  await SpecialPowers.popPrefEnv();
});
