# Testing Freighter on your Windows PC (about 25 minutes)

Nothing here changes your music files. Freighter only **reads** them, and writes its reports and copies
into `Music\Freighter` in your user folder, which you can delete at the end. No Python or other installs needed.

---

## Step 1: Download the program (3 min)

1. On the PC, open **https://github.com/chasubowl-creator/freighter/releases** (no sign-in needed).
2. Under the newest release, click **freighter-windows.zip**. If the browser says the file isn't commonly
   downloaded, choose **Keep**.
3. In Downloads, right-click **freighter-windows.zip** → **Extract All… → Extract**.
4. Move the extracted **freighter-windows** folder to your **Desktop**. Inside are `freighter.exe` (the mover), `manifest.exe`
   (the plugin list), `crate.exe` (the sample sorter), `START HERE.txt` and this guide. Always run them from the
   extracted folder, not from inside the zip.

## Step 2: Open it (1 min)

Double-click **freighter.exe**.

Windows will probably show **"Windows protected your PC"**. That's because Freighter isn't paid-signed
yet, not because anything is wrong. Click **More info → Run anyway**. Rarely, antivirus wrongly flags
programs packaged this way. If that happens, take a photo of the warning and send it rather than
forcing it.

A window opens with a numbered menu.

Before going on, **close FL Studio and Ableton** if they're open.

## Step 3: Check this copy works (1 min)

Type **t** and press Enter. Freighter checks itself: its photo and fonts, the app page, and a small practice move
in a stand-in folder (your real files aren't touched). It should end with **Self-check passed.**

If it says **Self-check FAILED**, take a photo of the window and send it, and stop there: the rest of the test
would only find the same problem.

Press Enter to go back to the menu.

## Step 4: Scan your plugins (2 min)

Type **1** and press Enter. Your plugin report opens in the browser. Check:
- Are your main plugins listed?
- Look at the **Safety check** section. **Changed after signing** means a plugin's files were changed after
  its maker signed them. Note any of those.

Press Enter to go back to the menu.

## Step 5: See what a move would take (1 min)

Type **2** and press Enter. When it asks **Which projects?**, press Enter (all of them). It lists everything
Freighter would move, with a **total** at the bottom.
- Are your FL Studio projects and sample folders there?
- Are your plugin presets there? They show up as **Plugin presets and data**, for example `Xfer` for Serum.
  Very big plugin folders (sound libraries) are listed separately as "Not packed, because they're big".
- Look at **Plugins that come along**: plugins that are only files, which the new PC gets without a download.
  The line under it names the plugins that install from their maker instead. Does each one sit in the right
  list? Anything that looks wrong (say, a plugin you know needs a sign-in listed as coming along) is great
  feedback.
- If there's a **Not copied, for safety** line, note which plugins it names and the reason. Freighter
  doesn't copy those; on a real move you'd install a fresh copy from the maker.
- Anything missing, like samples on another drive? Note it down. That's useful feedback.
- Read any notes under the list:
  - **"already missing"**: samples your projects use that aren't on the PC any more (maybe an unplugged drive).
  - **OneDrive**: files that only live in the cloud and would download while packing.
  - **"come with installed programs"**: samples from FL Studio's or Ableton's own sounds. These are fine;
    they come back when you install the program on the new computer.
  Take a photo of these notes.

## Step 6: Rehearse the move (5–20 min)

The rehearsal needs **free space of about twice the total** from Step 5. To check, open File Explorer →
**This PC** and look at the C: drive.

Type **3** and press Enter, then press Enter again at **Which projects?** At the end it prints either:
- **PASS:** every sample your projects use survived the move, or
- **FAIL:** lists the samples it lost. That's a Freighter bug, and exactly what we're looking for.

The report also counts the plugins it copied into their plugin folders. Windows Security checks them twice
along the way (before packing, and before they go into the plugin folders). In a rehearsal those folders are
inside the rehearsal, so Windows doesn't ask for permission and your real plugin folders aren't touched.

**If C: is too small,** rehearse onto an external drive instead: type **9** to open the app, choose
**Rehearse first**, and under "Somewhere else" type the drive, for example `E:`. (Or use the command version
below: `freighter.exe rehearse --to E:\`)

**Optional, if the total is very big:** do Step 5 again and, at **Which projects?**, type a time range such as
`2024-03 to 2026-03`. Only the projects saved in that time come, with the whole kits they use (never a whole
library). Note how much smaller the total gets.

## Optional: try the app window (5 min)

Type **9** and press Enter. Freighter opens in your web browser: a `_freighter.exe` window over a photo of hills,
with the little courier waiting on the hill (he carries crates while Freighter works). It only runs on your PC.
- **Start packing** shows the same list as Step 5, with tick boxes. You don't need to pack anything.
- **Check my plugins** shows **Plugins for the new computer**: the plugins that won't come along, by brand.
  Open a few brands. Does each show the right app to install from (Native Access, Waves Central…), and are your
  plugins under the right brand? Plugins under **Other makers** are ones Freighter doesn't know the brand of.
- **Rehearse first** runs the same rehearsal as Step 6, with a results page; you don't need to run it twice.

Close the tab and the window when you're done. Screenshots of anything confusing or ugly are very welcome.

## Optional: check Windows' permission prompt (2 min)

On a real move, plugins that lived in Program Files go back there, and Windows asks for permission once. A
rehearsal never asks, so this checks that step on its own:

1. In the freighter-windows folder, click the address bar, type `cmd` and press Enter.
2. Type `freighter.exe selftest --permission` and press Enter.
3. Windows asks whether to allow Freighter to make changes to your device. Choose **Yes**.
4. It should end with **Permission check passed.** Freighter put one tiny file in
   `C:\Program Files\Common Files\Freighter Selftest` and took it out again. Nothing else changes.

Take a photo of the window, whatever it says.

## Optional: try a Wi-Fi move (10 min, needs a second computer)

This checks that two computers find each other on your network. It sends one small folder and unpacks nothing.
The second computer needs Freighter too (Step 1), on the same Wi-Fi or plugged into the same router.

1. **On the second computer:** open Freighter, type **9**, and choose **Receive over Wi-Fi**. It shows a code
   like `K7QM-4XPA`.
2. If Windows asks whether Freighter may use networks, tick **Private networks** and choose **Allow**. (A Mac
   asks about incoming connections: choose **Allow**.) Take a photo of the prompt. Chose Cancel by mistake?
   Open **Windows Security → Firewall & network protection → Allow an app through firewall → Change
   settings**, and tick **Private** next to freighter.
3. **On this PC:** type **9**, choose **Send over Wi-Fi**, and untick everything except one small folder.
4. Pick the second computer from the list (or type the address it shows), then type the code. Note the
   speed it shows.
5. **On the second computer:** when it says everything arrived, click **← Back** instead of unpacking. Under
   **On this computer**, choose **Delete it**.

If the second computer isn't in the list, or it says it can't connect, take a photo: that's exactly what
this step is for. A VPN or a guest Wi-Fi network can hide computers from each other.

## Step 7: Send the results back

Send these back (Google Drive or email both work). The window shows where each one was saved:
- `rehearsal-report.txt`, in `C:\Users\<you>\Music\Freighter\Rehearsal` (or in `E:\Freighter Rehearsal` if you
  rehearsed onto another drive)
- `plugins.csv`, in the `manifest-...` folder inside `C:\Users\<you>\Music\Freighter\Reports`
- `freighter-crash.txt`, if Freighter saved one in `Music\Freighter`
- the photo of the permission check, if you ran it
- photos from the Wi-Fi move (the prompt, the speed, any message), if you tried it
- a photo of anything in the window that looks like an error

## Step 8: Clean up

Delete the **Rehearsal** folder in `Music\Freighter` (or `Freighter Rehearsal` on the other drive), or choose
**Delete them** under "On this computer" on the app's home screen. Your real files were never changed.

---

## Command version (for more options)

In the folder with freighter.exe, click the address bar, type `cmd`, press Enter, then for example:

    freighter.exe selftest      (checks this copy of Freighter works; ends with "Self-check passed.")
    freighter.exe pack --list
    freighter.exe rehearse --to E:\
    freighter.exe rehearse --skip used-3fa2b1c9      (use an ID from the pack --list output)
    manifest.exe --extra-dir "D:\VST"
    manifest.exe --virus-scan

`--virus-scan` also checks every plugin with Microsoft Defender (slower).

**Stuck?** Take a photo of the window and send it. Error messages are the most useful thing. You can also type
**r** in the menu (or click **Report a problem** in the app) to open a short form on GitHub with Freighter's version
already filled in; it needs a GitHub account.
