# Expenses

A private, offline expense tracker for iPhone. It is one static web page, installed to the home screen from Safari.

- **Your data stays on your phone.** Entries are saved in the browser's `localStorage` on the device. There is no server, account, sync or analytics, and this repository contains only the empty app.
- **Works offline** after the first visit, through a service worker.
- Light and dark mode, in the style of iOS.

Live app: https://tanmaydarmorha.github.io/expense-tracker/

## Install on iPhone

1. Open the link above in **Safari** while online.
2. Tap **Share → Add to Home Screen → Add**.
3. Open it once from the home-screen icon while still online, so it saves itself for offline use.
4. From then on it works in airplane mode.

The home-screen app has its own storage, separate from Safari tabs, so always use the icon. Deleting the icon deletes its data.

## Back up

Use **Save Backup File** every few weeks and save the CSV to Files or iCloud Drive. **Restore from Backup** merges a file back in: it keeps every entry already on the phone and adds the ones it doesn't have, matched by each entry's unique ID (older backups without an ID column are matched by date, category, payment, total and note). Monthly limits are not part of the backup.

## Updating the app

Files: `index.html`, `sw.js`, `manifest.webmanifest`, and the icons made by `make_icons.py`.

**Bump `VERSION` in `sw.js` every time any app file changes**, or installed phones keep the old version. Updates arrive the next time the app is opened online and take effect on the following launch.

Never rename the storage key `expense-tracker-v1` or change what its fields mean without a migration that keeps every existing entry.

To regenerate icons:

```
python3 -m venv .venv && .venv/bin/pip install pillow && .venv/bin/python make_icons.py
```
