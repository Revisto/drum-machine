[license-url]: https://github.com/revisto/drum-machine/blob/main/COPYING
[license-image]: https://img.shields.io/github/license/revisto/drum-machine.svg?style=for-the-badge
[flathub-url]: https://flathub.org/apps/io.github.revisto.drum-machine
[flathub-image]: https://img.shields.io/flathub/v/io.github.revisto.drum-machine?logo=flathub&style=for-the-badge
[installs-image]: https://img.shields.io/flathub/downloads/io.github.revisto.drum-machine?style=for-the-badge
[issues-url]: https://github.com/revisto/drum-machine/issues
[issues-image]: https://img.shields.io/github/issues/revisto/drum-machine?style=for-the-badge
[persian-gnome-badge]: https://gnome-fa.github.io/assets/badges/persian-gnome.svg
[persian-gnome-url]: https://gnome_fa.t.me/

[circle-url]: https://apps.gnome.org/DrumMachine/
[circle-image]: https://circle.gnome.org/assets/button/badge.svg

<div align="center">
  <img src="data/icons/hicolor/scalable/apps/io.github.revisto.drum-machine.svg" width="128" height="128">

  # Drum Machine

  **Create and play drum beats**

  [![GNOME Circle][circle-image]][circle-url] [![Persian GNOME][persian-gnome-badge]][persian-gnome-url]

  [![License][license-image]][license-url]
  [![Flathub][flathub-image]][flathub-url]
  [![Issues][issues-image]][issues-url]
  [![Installs][installs-image]][flathub-url]


  <img src="data/screenshots/drum-machine-dark.png">
</div>

## Description
Drum Machine is a modern and intuitive application for creating, playing, and managing drum patterns. Perfect for musicians, producers, and anyone interested in rhythm creation, this application provides a simple interface for drum pattern programming.

## Features
- Intuitive grid-based pattern editor with **infinite pages**
  - Navigate through unlimited pattern pages using carousel interface
  - Create complex drum sequences across multiple pages
- **Custom samples with MIDI mapping**
  - Add your own drum sounds
  - Map samples to specific MIDI notes for export
- Adjustable BPM control
- Volume control for overall mix
- Save and load patterns
- Multiple drum sounds including kick, snare, hi-hat, and more
- **Audio & MIDI export**
  - Export patterns in WAV, FLAC, Ogg Vorbis, and MP3 formats
  - Export as MIDI files with proper note mapping
  - Add artist name, song title, and cover art metadata
  - Configurable pattern repeat count for longer exports
- Keyboard shortcuts for quick access to all functions
- Modern GTK4 and libadwaita interface

## Install

<a href="https://flathub.org/apps/details/io.github.revisto.drum-machine">
<img width="200" alt="Download on Flathub" src="https://flathub.org/api/badge?svg&locale=en"/>
</a>

### Build from source

You can clone and run from GNOME Builder.

To build manually, you need:

- [Meson](https://mesonbuild.com/) and Ninja
- GTK 4, libadwaita and PyGObject
- [blueprint-compiler](https://gitlab.gnome.org/GNOME/blueprint-compiler)
- gettext and desktop-file-utils
- FFmpeg (for audio export)
- The Python packages in [`requirements.txt`](requirements.txt) (pygame needs SDL2 and SDL2_mixer for audio)

#### Linux

Install the dependencies above with your distribution's package manager, then:

```sh
python3 -m venv --system-site-packages .venv
.venv/bin/pip install -r requirements.txt

PATH="$PWD/.venv/bin:$PATH" meson setup _build --prefix="$PWD/_install"
PATH="$PWD/.venv/bin:$PATH" meson install -C _build

XDG_DATA_DIRS="$PWD/_install/share:$XDG_DATA_DIRS" _install/bin/drum-machine
```

#### macOS

Install the dependencies with [Homebrew](https://brew.sh/):

```sh
brew install meson ninja libadwaita pygobject3 blueprint-compiler gettext \
  adwaita-icon-theme desktop-file-utils ffmpeg sdl2 sdl2_mixer sdl2_image sdl2_ttf
```

Create a virtual environment using the same Python version that Homebrew's
PyGObject is built for (check with `ls $(brew --prefix pygobject3)/lib`).
At the time of writing, this is 3.14:

```sh
$(brew --prefix)/bin/python3.14 -m venv --system-site-packages .venv
.venv/bin/pip install -r requirements.txt
```

Then build and run:

```sh
export PATH="$PWD/.venv/bin:$(brew --prefix gettext)/bin:$PATH"
meson setup _build --prefix="$PWD/_install"
meson install -C _build

XDG_DATA_DIRS="$PWD/_install/share:$(brew --prefix)/share" _install/bin/drum-machine
```

If the app fails with `mixer module not available`, pygame was built without
SDL2_mixer. Make sure `sdl2_mixer` is installed and reinstall pygame with
`.venv/bin/pip install --force-reinstall --no-cache-dir --no-deps pygame`
(`--no-cache-dir` keeps pip from reusing a previously built wheel without audio).

##### Packaging as a macOS app

After building, you can wrap the local build in an `.app` bundle with the
official icon, so it can be started from Finder, Launchpad or the Dock. The
bundle launches the build in this checkout, so it only works on this machine
and stops working if the repository is moved. Rerunning `meson install -C _build`
updates the app without recreating the bundle.

Rendering the icon needs `rsvg-convert` (`brew install librsvg`). From the
repository root:

```sh
APP="dist/Drum Machine.app"
mkdir -p "$APP/Contents/MacOS" "$APP/Contents/Resources" dist/AppIcon.iconset

# Convert the official SVG icon to .icns
SVG=data/icons/hicolor/scalable/apps/io.github.revisto.drum-machine.svg
for s in 16 32 128 256 512; do
  rsvg-convert -w $s -h $s "$SVG" -o dist/AppIcon.iconset/icon_${s}x${s}.png
  rsvg-convert -w $((s*2)) -h $((s*2)) "$SVG" -o dist/AppIcon.iconset/icon_${s}x${s}@2x.png
done
iconutil -c icns dist/AppIcon.iconset -o "$APP/Contents/Resources/AppIcon.icns"
rm -r dist/AppIcon.iconset

# Launcher script
cat > "$APP/Contents/MacOS/drum-machine" <<EOF
#!/bin/bash
export PATH="$PWD/.venv/bin:$(brew --prefix)/bin:\$PATH"
export XDG_DATA_DIRS="$PWD/_install/share:$(brew --prefix)/share"
exec "$PWD/_install/bin/drum-machine" "\$@"
EOF
chmod +x "$APP/Contents/MacOS/drum-machine"

# Bundle metadata
cat > "$APP/Contents/Info.plist" <<EOF
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
  <key>CFBundleName</key><string>Drum Machine</string>
  <key>CFBundleIdentifier</key><string>io.github.revisto.drum-machine</string>
  <key>CFBundlePackageType</key><string>APPL</string>
  <key>CFBundleExecutable</key><string>drum-machine</string>
  <key>CFBundleIconFile</key><string>AppIcon</string>
  <key>NSHighResolutionCapable</key><true/>
</dict>
</plist>
EOF
```

Then open `dist/Drum Machine.app` or move it to `/Applications`.

## Contribute
We need your help to make Drum Machine better!
There are lots of features that can be added, and we would love to see your contributions.

If you want to contribute to this project, you can fork the repository and submit a pull request. You can also report a bug or request a feature by opening an issue.

See [CONTRIBUTING.md](CONTRIBUTING.md) for branching workflow and contribution guidelines.

Your contributions are extremely welcome and appreciated.

## Translations
Drum Machine uses [GNOME Damned Lies](https://l10n.gnome.org/) for translation management. If you'd like to contribute translations, please visit the [Drum Machine translation page](https://l10n.gnome.org/module/drum-machine/) on GNOME Damned Lies rather than submitting pull requests with translation files.

## Credits
Developed by **[Revisto](https://github.com/revisto)**

Special thanks to **[Sepehr](https://github.com/sepehr-rs)** for triaging issues and helping maintain the project.

Special thanks to **[Tobias Bernard](https://tobiasbernard.com)** from the GNOME Circle Committee for helping Drum Machine look the way it does now and for all his valuable contributions.

Thanks to all contributors who help improve Drum Machine through code, bug reports, and feature requests.

Thanks to everyone contributing translations on [GNOME Damned Lies](https://l10n.gnome.org/module/drum-machine/), your work makes Drum Machine accessible to users worldwide.

<p>
  <a href="https://mastodon.social/@revisto" title="Mastodon">
    <img src="https://img.shields.io/badge/Revisto-6364FF?style=for-the-badge&logo=mastodon&logoColor=white" />
  </a>
  <a href="https://linkedin.com/in/revisto" title="LinkedIn">
    <img src="https://img.shields.io/badge/Revisto-0077B5?style=for-the-badge&logo=linkedin&logoColor=white" />
  </a>
</p>

## ❤️ Sponsor this project
Drum Machine is free software. If you like it and would like to support and fund it, you may donate through one of the platforms listed in the GitHub Sponsor section. Any amount will be greatly appreciated 🤩.

## License
This program is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.

## Code of Conduct
We follow the [GNOME Code of Conduct](https://wiki.gnome.org/Foundation/CodeOfConduct) to ensure a welcoming environment for everyone. Be kind, be respectful, and help us build something awesome and fun together. 
