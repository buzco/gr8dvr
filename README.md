# GR8DVR

Free firmware + importer for the common 53×33 mm **mini FPV DVR** (MJPEG, 3 buttons, 400 mAh) when used as a
capture box for analog / MiniDV camcorders. By Buzco · [gr8success.xyz/pages/gr8dvr](https://www.gr8success.xyz/pages/gr8dvr)

## Download
| System | File |
|---|---|
| Windows 10 / 11 | [GR8DVR.exe](https://github.com/buzco/gr8dvr/releases/latest/download/GR8DVR.exe) |
| macOS 11+ · Apple Silicon (M1-M4) | [GR8DVR-macOS-AppleSilicon.zip](https://github.com/buzco/gr8dvr/releases/latest/download/GR8DVR-macOS-AppleSilicon.zip) |
| macOS 11+ · Intel | [GR8DVR-macOS-Intel.zip](https://github.com/buzco/gr8dvr/releases/latest/download/GR8DVR-macOS-Intel.zip) |

GR8DVR is new and not code-signed. **Windows:** "unrecognised app" → More info → Run anyway.
**macOS:** unzip, drag GR8DVR to Applications, then right-click → Open the first time
(macOS 15+: System Settings → Privacy & Security → Open Anyway).

## What the GR8DVR firmware does
- **True 50i**: every field recorded (stock drops half), centred 704 px D1, always D1 whatever the menu says
- **Finest JPEG quality**, higher bitrate target, gentle write-buffer brake (no 2 s blocky dips)
- **31 kHz audio** (stock 8 kHz)
- **Buttons**: MENU = record, ▶ = next look 0-8 (red LED flashes the number), ◀ = 60 / 30 fps
- **Your start-up defaults**: the builder bakes your chosen look and frame rate into your personal firmware
- **Per-frame look stamps**: the importer grades each part of a clip with the look you picked while filming

## The GR8DVR app (Windows + macOS)
- **Import & Convert**: one tab for everything. Finds Mini DVR cards, AVCHD camcorders and camera cards by itself;
  AVCHD (.MTS), DV, AVI, MOV, MKV, VOB… → MP4 / H.265 / ProRes / GIF / MP3 with preview, rotate, date-based names and an
  "already imported" memory. Mini DVR clips are recognised (▶ Mini DVR) and woven 50i → smooth 50p or cinematic 25p,
  with edge crop and looks → H.264 MP4.
- **Mini DVR Firmware Builder**: **Try first** (runs once from RAM, nothing flashed) · **Install** · **Restore stock**.
  The app includes Eachine's original ProDVR `CRESFW.BIN` (unmodified, © Eachine, see `NOTICES.txt`) and applies
  GR8DVR's patches to it on your computer, checking every byte. Nothing to download separately.
- Run from source on any OS: `pip install numpy`, install ffmpeg, then `python app/gr8dvr.py`.

## Looks
0 None · 1 Black Fix · 2 Thermal · 3 Viridis · 4 Turbo · 5 Aerochrome IR · 6 Light Trails · 7 Trichrome · 8 Halation

Slots 6-8 react to what is in front of the lens: **Light Trails** (bright lights leave comet tails when things move),
**Trichrome** (red, green and blue taken a moment apart: movement splits into rainbow ghosts), **Halation** (film glow
around bright light).

**Sound Glitch** is a switch in the app, on top of any look: sudden sounds in the clip (a clap, a knock, a bass hit)
tear the picture apart; the strongest make it slip like a VHS losing hold.

1.2 changed the slots: clips filmed with 1.0 on looks 2-8 now import with the 1.2 look in the same slot. No re-flash
is needed for 1.2: the looks are applied by the app.

## Credits & licences
- Built on **[open-minidvr-50i](https://github.com/eonflux7/open-minidvr-50i)** by eonflux7 (MIT): 50i capture,
  RAM boot, poke hook, audio clock, `weave.py` (in `app/gr8core/weave.py`; GR8DVR 1.2 changes how it detects field order, see the file).
- The builds bundle **FFmpeg** as separate executables (GPL; Windows build by BtbN, macOS static build from
  ffmpeg.martin-riedl.de; source: https://ffmpeg.org).
- GR8DVR code: MIT. Eachine's original firmware is included unmodified for convenience; all rights belong to
  Eachine / the manufacturer and no ownership is claimed (rights holders: contact us via gr8success.xyz).
- Credits: Eachine (base firmware), eonflux7 / open-minidvr-50i (MIT, the research this builds on), FFmpeg (GPL),
  NumPy (BSD), Python/Tk (PSF). Full text in `NOTICES.txt`.
- Flashing firmware is at your own risk. Keep the battery charged and USB connected while the DVR updates.
