# Moving your studio with Freighter

**Plugins that are only files come along** (most free and indie plugins): they go back in their plugin
folders, nothing to download. **The rest move as a list**: plugins from Native Access, Waves Central and other
installer apps are installed from those apps, and their sound libraries can come along.
**Your own files move as files**: projects, presets, recordings, and every sample your projects use.

**Two ways to move:**
1. **Over Wi-Fi**, when both computers are at home on the same network. No drive needed: see
   [Moving over Wi-Fi](#moving-over-wi-fi-no-drive) below.
2. **Through an external drive**, with enough free space (step 2 shows how much). Steps 2 and 4 cover it.

For the drive, format it as **exFAT**, which both Windows and Mac can read and write. NTFS drives are read-only on a
Mac, and FAT32 can't hold files over 4 GB. To format: Windows, right-click the drive → Format → exFAT;
Mac, Disk Utility → Erase → ExFAT. Formatting erases the drive.

## 1. Get Freighter on both computers

From **https://github.com/chasubowl-creator/freighter/releases**, download **freighter-windows.zip** (or
**freighter-mac.zip** for an Apple Silicon Mac, **freighter-mac-intel.zip** for an Intel Mac) from the newest release. No sign-in needed. Unzip it (on
Windows: right-click → Extract All; don't run it from inside the zip). You get `freighter` (the mover),
`manifest` (the plugin list) and `crate` (the sample sorter). No other installs needed. Windows may say "Windows protected your PC": click **More info → Run anyway**. A Mac blocks it the first
time: open **System Settings → Privacy & Security**, scroll down and click **Open Anyway**.

## 2. On the old computer

Double-click **freighter**. In the menu:

- **2: See what a move would take.** It finds your FL Studio and Ableton folders, every folder your
  projects pull samples from (such as a drum kit folder on the Desktop), and your plugin presets (such as
  `Documents\Xfer` for Serum). Very big plugin folders, usually sound libraries, are listed but left out
  unless you add them. Plugins that are only files are listed under "Plugins that come along"; the others
  are named as installing from their maker. Note the total size.
- **4: Pack for the move onto a drive.** Plug in the drive, then drag it into the window when asked.
  If it gets interrupted, choose 4 again. It picks up where it stopped. Freighter keeps the computer awake
  while it copies. When it's done, **eject the drive** before unplugging it.
- **Check the drive.** When packing finishes, say yes to "Check the drive now?" (or in the app, click **Check the
  drive**; or run `freighter verify E:\`). Freighter reads every file back and compares it with the original, so
  a bad drive or cable shows up while the old computer still has your files. For the best check, unplug the
  drive and plug it back in first. Any damaged copy is removed: pack again and only those are copied again.

Installers and programs found in sample folders are left behind on purpose, and listed in `left-behind.txt`.

### Bring only some projects (optional)

If moving everything is too much data, bring only the projects you last saved in a time range, for example
March 2024 to March 2026. In the app, choose **Only projects last saved from … to …** on the "What a move would
take" screen; in the menu, type the range when it asks **Which projects?** (for example `2024-03 to 2026-03`);
on the command line, add `--since 2024-03 --until 2026-03`.

- Projects saved outside the range stay on the old computer. The bundle lists them in `projects-left-out.txt`.
- For every sample those projects use, the **whole kit** it belongs to comes, but never the folder of other
  kits above it. For example, the "Tech House Kit" in `House`, but not the rest of `House`.
- Your sample libraries (FL's browser folders) aren't moved whole; each is listed with its size, so you can
  tick one in the app (or add it with `--include "D:\Samples"`) to take all of it.
- Your FL Studio and Ableton folders, presets and plugin presets still come, minus the old project files.

### Sound libraries (Kontakt, Omnisphere, Spitfire…)

Freighter lists the sound libraries it finds, with their size, but takes one only if you tick it (or add it with
`--include`). They're big, and most makers' apps can also install them again on the new computer. If you take
one, the results on the new computer show that maker's steps to reconnect it: for Native Instruments, Native
Access → Refresh → Library > All → Repair → Locate; for Omnisphere, point it at the moved STEAM folder when it asks.

## Moving over Wi-Fi (no drive)

Do step 1 first, so Freighter is on both computers. Then:

1. **New computer:** double-click **freighter** and type **w** (or type **9** and choose **Receive over
   Wi-Fi**). It shows a code like `K7QM-4XPA`. Leave it open.
2. **The first time,** Windows asks whether Freighter may use networks: tick **Private networks** and choose
   **Allow**. If your Wi-Fi is set to Public, set it to Private (Settings → Network & internet → Wi-Fi → your
   network). A Mac asks about incoming connections: choose **Allow**.
   Chose Cancel by mistake? Windows then blocks Freighter: open **Windows Security → Firewall & network
   protection → Allow an app through firewall → Change settings**, and tick **Private** next to freighter.
3. **Old computer:** type **s** (or type **9** and choose **Send over Wi-Fi**). Pick the new computer from the
   list, or type the address the new computer shows. Then type the code.
4. **Wait.** Both screens show progress and time left. Keep both computers plugged in, with their lids open.
   If it stops (the Wi-Fi drops, a lid closes), send again: it carries on where it stopped.
5. **New computer:** when everything has arrived, unpack it (say yes to "Unpack it now?"; the app goes
   straight there). The files are moved into place, not copied again, so you only need room for one copy.
   Then carry on from step 4's repair and check.

Good to know:
- **Private:** everything goes straight from one computer to the other, never through the internet, encrypted
  with a key made from the code. After 5 wrong codes the new computer shows a new one.
- **Speed:** Wi-Fi often manages 10–40 MB/s, so 300 GB can take 2–8 hours. A network cable from each computer
  to the router is much faster, and you can plug one in partway through.
- **Not in the list?** Both computers must be on the same network (not a guest Wi-Fi), with any VPN turned
  off. A security app with its own firewall (Norton, Bitdefender, McAfee…) may need to allow Freighter too.
- **Windows ↔ Mac:** plugins for the other system aren't sent, since they wouldn't run. Step 5 lists what to
  install.

## 3. Before you wipe or sell the old computer

Keep it as it is until your projects open and play on the new one.

- [ ] **Deactivate plugin licenses**, so they free up for the new computer:
  - [ ] iLok License Manager (PACE/iLok plugins)
  - [ ] Waves Central → Licenses
  - [ ] Native Access (Native Instruments)
  - [ ] Arturia Software Center
  - [ ] Plugin Alliance Installation Manager
  - [ ] Any other maker with a license app or activation limit
- [ ] Samples on another drive that step 2 didn't show? Run `freighter pack --to E:\ --include "D:\Samples"`.

## 4. On the new computer

Double-click **freighter**:

- **5: Unpack a bundle from the drive.** Drag the `Freighter-...` folder from the drive into the window.
  FL Studio and Ableton folders go where the new computer expects them. Every file is checked against the
  original as it's copied. Sample folders:
  - **Same kind of computer** (Windows → Windows, Mac → Mac): back to the same places as before, e.g. your
    Desktop kits onto the new Desktop and `D:\Samples` onto D:, if the new computer has that drive. Projects then
    find everything without any repair. (`--keep-together` puts them all in `Music/Freighter` instead.)
  - **Windows ↔ Mac**, or a drive the new computer doesn't have: `Music/Freighter/<old computer's name>/`, and
    step 6 repairs the projects.
- **6: Repair projects after unpacking.**
  - **Ableton Live 11 and 12:** sample paths are rewritten to the new locations. The original of each
    changed project is kept in a `Freighter backup` folder next to it.
  - **Ableton Live 10 or older:** open the project, then File > Manage Files > Locate.
  - **FL Studio:** sample paths in each project are rewritten to the new locations, the same way, with the
    original kept in a `Freighter backup` folder. Close FL Studio first; Freighter won't change projects while
    it's open.

- **7: Check my projects.** Every project, and whether it's ready: every sample found and every plugin
  installed. Problems come first, with the missing samples and plugins named. Then the plugins to install,
  grouped by the app each maker uses (Native Access, Waves Central, Arturia Software Center…), so you install
  app by app instead of plugin by plugin. In the app: **Check my projects** and **Check my plugins**.

Unpacked into the wrong place, or changed your mind? `freighter undo-unpack` removes everything the unpack
created and puts repaired projects back. Files you've changed since are kept.

## 5. Reinstall plugins

Plugins that came along are already back in their plugin folders. Windows Security checked them on both
computers first; any it flagged were left out ("not copied, for safety"): install a fresh copy of those
from the maker. Putting them in Program Files needs permission, so **Windows asks once while unpacking:
choose Yes**. (If you choose No, they wait in
`Music\Freighter\<old computer>\Plugins`; unpack again and choose Yes.) Then let FL Studio find them:
**Options → Manage plugins → Find installed plugins**. If one asks for its serial or to sign in, enter it
again; if one won't load, install it from its maker.

For the rest, open the app's **Check my plugins** page: each brand shows the app or account page its plugins
install from, with your plugins listed under it. Tick them off as you go; **Check again** ticks off whatever
is now installed. On the command line, unpack prints the exact command at the end. In a command window opened in Freighter's folder it looks like:

    manifest.exe --compare "C:\Users\<you>\Music\Freighter\<old computer>\plugins-<old computer>.csv"

(on a Mac: `./manifest --compare "/Users/<you>/Music/Freighter/<old computer>/plugins-<old computer>.csv"`).
The report lists every plugin from the old computer that isn't installed yet, grouped by maker.
Run it again after installing to watch the list shrink.

## 6. Check before you're done

- [ ] Open 2–3 important projects and play them through.
- [ ] Only then wipe the old computer.
