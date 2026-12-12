/* This Source Code Form is subject to the terms of the Mozilla Public
 * License, v. 2.0. If a copy of the MPL was not distributed with this
 * file, you can obtain one at http://mozilla.org/MPL/2.0/. */

add_task(async function testLastMailWindowMinimizes() {
  registerCleanupFunction(() => window.restore());

  window.requestWindowClose();
  await TestUtils.waitForCondition(
    () => window.windowState == window.STATE_MINIMIZED,
    "Closing the last mail window should minimize it"
  );
  Assert.ok(!window.closed, "The mail window is still running");
  window.restore();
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
