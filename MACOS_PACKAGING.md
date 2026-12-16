# Packaging as a macOS app

These steps assume you have already built Drum Machine from source as described
in the [macOS build instructions](README.md#macos).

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
