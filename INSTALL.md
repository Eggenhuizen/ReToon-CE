# Installing and recovering ReToon CE on Toon 2

**ReToon CE 2.0 is a preview.** The example below builds a full image from the
1.118-rc5 source tag. The hardware result in the [README](README.md#development-and-stable)
covers the maintainer's installation. An independently built image needs its
own test. Toon 1 has a different kernel and recovery process. Do not use these
commands on Toon 1.

## Choose a route

| Your starting point | What to do |
| --- | --- |
| Toon 2 running ReToon 1.118 with working web admin, SSH and `toon-update` | [Back up](#back-up-before-changing-anything), then use the full-image route below. |
| Original Toon software only | This guide assumes ReToon is already running. Review the [upstream setup information](https://github.com/ToonSoftwareCollective/ReToon-images) first. Do not feed CE source archives to the setup app. |
| An installation with a custom startup script or CE display overlay | Ask its maintainer to confirm compatibility and provide a rollback plan first. An overlay can replace files again at boot. |
| A failed update or a Toon that will not start | Go to [Recovery](#recovery) before attempting another update. |

For other base versions, check their updater and recovery instructions first.
The commands below assume the 1.118 updater and dashboard API.

GitHub's **Source code** downloads contain development files. The maintainer's
private CE display package updates selected files on a matching system. **Neither
is a firmware image.** Only use a complete Toon 2 image and its matching manifest.

## Back up before changing anything

1. Work on site with the owner's approval, reliable power and a working fallback
   for heating. A full restart interrupts control. If heating cannot be interrupted
   safely, postpone the update.
2. Record the model, installed version, thermostat mode, schedule, sensors and
   boiler connection. Check that you can sign in to the original software and
   reach ReToon again from it. Save a known-good **previous full image and its
   matching checksum file** off the device. If either is missing, stop here.
3. In the CE web admin open **System → Maintenance → Update and restart**.
   Set **Update by itself** to **Never** (Dutch **Systeem → Onderhoud →
   Vanzelf bijwerken → Nooit**) and verify it after reloading. The built-in
   update button installs official ReToon and can replace CE.
4. Save all dashboard edits and stop editing. On a Linux computer with
   OpenSSH, curl, Git and Python 3, replace `your-toon.local` with the actual
   name shown on the Toon. Verify the SSH host key before trusting it. Use a
   private, encrypted disk. The backup can contain passwords, keys and tokens.

Run the computer examples in Bash as a regular user. Keep the same terminal for the backup
and build. Stop on any error. Never upload the backup or serve its directory.

```bash
umask 077
toon=your-toon.local
backup=$(mktemp -d "$HOME/retoon-backup.XXXXXXXX")
printf 'Keep this directory: %s\n' "$backup"
ssh "root@$toon" 'cat /proc/device-tree/model; echo; cat /etc/retoon-version; command -v toon-update; df -k /mnt/data; if test -d /mnt/data/toon-os/bootscripts; then ls -l /mnt/data/toon-os/bootscripts; fi'
```

Confirm **Toon 2**, a working updater and enough free data space. The 1.118
updater requires more than 60,000 KiB free. Review any startup scripts before
continuing. A missing optional `bootscripts` directory is normal.

```bash
(
  set -eo pipefail
  cd "${backup:?Missing backup directory}"
  ssh "root@$toon" 'cd /mnt/data/toon-os && {
    set -- config
    if test -d apps; then set -- "$@" apps; fi
    tar -cf - "$@"
  }' > settings.tar
  tar -tf settings.tar > inventory.txt
  grep -q '^config/' inventory.txt
  ssh "root@$toon" 'cat /mnt/data/toon-os/config/web-cert.pem' > toon.pem
  curl -fsS --cacert toon.pem -u admin "https://$toon/cgi-bin/api/dashboard" -o dashboard.json
  python3 -c 'import json; assert isinstance(json.load(open("dashboard.json"))["views"], list)'
  sha256sum settings.tar dashboard.json > SHA256SUMS
  sha256sum -c SHA256SUMS
)
```

Both checks must print **OK**. Review the inventory for your saved configuration
and installed apps. The separate dashboard export also captures a default
dashboard. This backup covers settings and installed apps. It cannot boot the Toon. Keep the printed path
and the previous image together. If certificate validation fails, confirm the
device name and certificate on the Toon before proceeding.

## Build a full image

Use a fresh build directory and the [Linux prerequisites](source/README.md#what-you-need).
Allow about 25 GB. Run these commands from a new, empty working directory. The example uses a fixed tag and a distinct local version
label. Keep the commit ID with the build. The CE interface adds its own RC suffix.

```bash
git clone --branch ce-1.118-rc5 --single-branch https://github.com/Eggenhuizen/ReToon-CE.git ReToon-CE
cd ReToon-CE/source
git rev-parse HEAD
```

For this example the commit must be `ca77887c8e266ba7ae8590285eb25f5dc61c2378`.
Keep these instructions open from the default branch. The older tag predates
this guide.

```bash
build="$HOME/retoon-build-118-rc5"
out="$HOME/retoon-images-118-rc5"
version=local-118
(
  set -eo pipefail
  test ! -e "$build" && test ! -e "$out" || exit 1
  ./buildroot/setup-buildroot.sh "$build"
  overlay="$build/board/quby/toon2/rootfs-overlay"
  sdma="$overlay/lib/firmware/imx/sdma/sdma-imx6q.bin"
  mkdir -p "$(dirname "$sdma")"
  curl -fL -o "$sdma" https://gitlab.com/kernel-firmware/linux-firmware/-/raw/20250211/imx/sdma/sdma-imx6q.bin
  expected=$(awk '$3=="lib/firmware/imx/sdma/sdma-imx6q.bin" {print $1}' buildroot/firmware-files.txt)
  printf '%s  %s\n' "$expected" "$sdma" | sha256sum -c -
  mkdir -p "$overlay/etc"
  printf '%s\n' "$version" > "$overlay/etc/retoon-version"
  make -C "$build" quby_toon2_defconfig
  make -C "$build"
  ./buildroot/make-release.sh "$build" "$version" "$out" toon2
)
```

## Verify and serve the image

Use only files you built or obtained from a trusted release. Verify provenance
before unpacking. Checksums detect corruption but do not authenticate a publisher.
On the computer, set the two paths below to the new matching pair. For rollback
use the saved pair instead. Use a fresh directory for each attempt.

```bash
image="$out/retoon-$version.tar.gz"
manifest="$out/retoon-$version/files.sha256"
(
  set -eo pipefail
  serve=$(mktemp -d "$HOME/retoon-serve.XXXXXXXX")
  mkdir "$serve/check" "$serve/public"
  cp "$image" "$serve/public/retoon-toon2.tar.gz"
  cp "$manifest" "$serve/public/files-toon2.sha256"
  tar -xzf "$serve/public/retoon-toon2.tar.gz" -C "$serve/check" --strip-components=1
  cd "$serve/check"
  cmp files.sha256 ../public/files-toon2.sha256
  printf '%s\n' boot.scr rootfs.squashfs toon2-initrd.cpio.gz.u-boot toon2-zImage toon2.dtb |
    LC_ALL=C sort > ../expected
  awk '{print $2}' files.sha256 | LC_ALL=C sort | cmp - ../expected
  sha256sum -c files.sha256
  cat version.txt
  python3 -m http.server 8000 --bind 127.0.0.1 --directory ../public
)
```

Check the version and **five OK results**. If a check fails, stop and obtain
a fresh matching pair. Leave this terminal running. Only
the image and manifest are served on the computer's loopback interface.
In a second terminal, set the same device name. Open an SSH session with
a remote loopback forward to the local server.

```bash
toon=your-toon.local
ssh -o ExitOnForwardFailure=yes -R 127.0.0.1:18080:127.0.0.1:8000 "root@$toon"
```

If forwarding is unavailable, stop. Do not open the server to the internet.

## Install from the Toon shell

In that SSH session, check the image first.

```sh
TOON_UPDATE_SRC=http://127.0.0.1:18080 toon-update check
cat /run/toon/update
```

Check that the server logged a request for `files-toon2.sha256`. The 1.118
updater can display the latest official GitHub release name even when using a
local image. Use the verified manifest and `version.txt` to identify your build.

- **current** — The installed files already match. Skip installation.
- **available** — Continue only if this is the intended image.
- **error**, unexpected output or lost connection — Stop and see [Recovery](#recovery).

```sh
TOON_UPDATE_SRC=http://127.0.0.1:18080 toon-update install &&
  test -e /run/toon/boot-retoon-once && echo "ReToon boot requested"
cat /run/toon/update
```

Keep power and both connections up. **Reboot only if both** `ReToon boot requested`
**and** the state `done` appear for this attempt. If either is missing, stop
and consult [Recovery](#recovery). Otherwise run `reboot` in the Toon shell.
Stop the computer's temporary server with Ctrl+C. The updater requests a
one-time ReToon boot.

## Verify the result

- Reconnect and check `cat /etc/retoon-version` against the saved image label.
  Open **System → Overview** and check the CE version.
- Check the clock, room temperature, target, program, active sensors and boiler
  connection against the values recorded earlier. Check whether the installed
  heating interface supports burner status. Stop if heating is unreliable.
- Check **Screen → Pages**, touch response, dimming, wake-up and integrations.
  Under **Apps → Available**, install or update CE Settings and Temperature
  Manager if needed. Grant Temperature Manager access under **Apps → Installed**
  only if you want it to edit heating settings.
- Verify automatic firmware updates are still off. To keep booting ReToon,
  check **System → Maintenance → Starting up → Always start ReToon** and
  select **Save** once the system works. Keep your recovery files.

## Recovery

| Situation | Action |
| --- | --- |
| Update failed or connection dropped | Keep power on. Reconnect and inspect `/run/toon/update`. If a write failed or progress is uncertain, do not restart. Record the error and seek help. |
| ReToon runs, but the new build is unsuitable | Use the [previous full image](#return-to-a-previous-build). |
| Only pages or settings are wrong | [Restore settings](#restore-settings) without reflashing. |
| You want the original Toon software | Use the [startup setting](#start-the-original-toon-software). |
| Toon 2 shows **ReToon rescue mode** | Use **WiFi** if needed. Use **Try ReToon again** after resolving the cause, or **Start the original Toon software** for fallback. |
| No usable interface or uncertain heating control | Use the planned heating fallback. Stop repeated restarts and seek qualified assistance. |

### Return to a previous build

Example: to return from your test image to official ReToon 1.118, use the
`retoon-toon2.tar.gz` and `files-toon2.sha256` you saved together from that
release. To return to an earlier CE build, use that build's own pair instead.
Check compatibility with your current apps and settings before downgrading.

Repeat [verification and serving](#verify-and-serve-the-image) with the two
saved paths, then [install](#install-from-the-toon-shell) and
[verify](#verify-the-result) again. The updater replaces system files.
It does not roll back saved app data or configuration. For a custom display
overlay, use the original maintainer's matching rollback package and procedure.

### Restore settings

First [make a fresh backup](#back-up-before-changing-anything) of the current state. Keep the earlier backup separate.
For missing settings, consult the saved [configuration files](docs/web-interface.md#settings)
privately and re-enter compatible values through the web admin. Check **Thermostat**
and **Week program** separately. Reinstall compatible apps from their trusted
source. Avoid overwriting credentials, startup scripts or the entire data partition.

To replace just the pages, close other editors and use a backup from the same
device with a compatible dashboard format. On the computer, set `old` to the
earlier backup directory. Use the current certificate and current web password.

```bash
umask 077
toon=your-toon.local
old="$HOME/retoon-backup.REPLACE"
(
  set -eo pipefail
  cd "$old"
  sha256sum -c SHA256SUMS
  tmp=$(mktemp -d "$HOME/retoon-check.XXXXXXXX")
  ssh "root@$toon" 'cat /mnt/data/toon-os/config/web-cert.pem' > "$tmp/current.pem"
  url="https://$toon/cgi-bin/api/dashboard"
  curl -fsS --cacert "$tmp/current.pem" -u admin -D "$tmp/headers" "$url" -o "$tmp/current.json"
  tag=$(awk 'tolower($1)=="etag:" {print $2}' "$tmp/headers" | tr -d '\r')
  printf '%s\n' "$tag" | grep -Eq '^"[0-9a-f]{64}"$'
  curl -fsS --cacert "$tmp/current.pem" -u admin -H "If-Match: $tag" \
    -H 'Content-Type: application/x-toon' --data-binary @dashboard.json "$url"
)
```

Expect `{"ok":true}`. On a conflict, reload the current dashboard and reconcile
changes before trying again. Never force an overwrite. Reopen **Screen → Pages**
and check the live and dimmed layouts. Keep the private recovery files encrypted.

### Start the original Toon software

With no update pending, open **System → Maintenance → Starting up**.
Clear **Always start ReToon**, select **Save**, confirm the save succeeded,
then choose **Restart**. This switches the boot destination. It does not erase
CE. To return, start ReToon from the original software using the ReToon app.

**Back to factory defaults deletes ReToon settings**, including WiFi, passwords,
pages and the heating program. It is not a rollback procedure.

For help, open a [ReToon CE issue](https://github.com/Eggenhuizen/ReToon-CE/issues)
with the model, versions, last successful step and sanitised error. Never attach
backups, private addresses, QR codes, credentials or camera images.

<!-- ReToon CE, 2026-12-22. External installation, backup and recovery guide. -->
