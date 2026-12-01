# Command line fallback

For when no MCP is available. Quote every path, they may contain spaces

## iOS simulator

```bash
xcrun simctl list devices available
xcrun simctl boot "<udid>"
xcrun simctl bootstatus "<udid>" -b
```

Pick a device that isn't booted, or create one with `xcrun simctl create "<name>" "<device type>" "<runtime>"` and delete it afterwards

Build and install:

```bash
xcodebuild -workspace "<App>.xcworkspace" -scheme "<scheme>" -destination "id=<udid>" -derivedDataPath "<tmp>/DerivedData" build
xcrun simctl install "<udid>" "<tmp>/DerivedData/Build/Products/Debug-iphonesimulator/<App>.app"
/usr/libexec/PlistBuddy -c 'Print CFBundleIdentifier' "<path to .app>/Info.plist"
xcrun simctl launch "<udid>" "<bundle id>"
```

Use `-project "<App>.xcodeproj"` when there's no workspace, and `xcodebuild -list` to find the schemes. Projects using Swift macros may need `-skipMacroValidation`

| Need | Command |
| --- | --- |
| Dark or light mode | `xcrun simctl ui "<udid>" appearance dark` |
| Screenshot | `xcrun simctl io "<udid>" screenshot "<file>.png"` |
| Recording | `xcrun simctl io "<udid>" recordVideo "<file>.mp4"` in the background, stopped with `kill -INT <pid>` |
| Permissions up front | `xcrun simctl privacy "<udid>" grant <service> "<bundle id>"`, `reset all` to undo |
| App logs | `xcrun simctl spawn "<udid>" log show --last 5m --predicate 'process == "<App>"'` |
| Crash reports | `~/Library/Logs/DiagnosticReports` |
| Shut down | `xcrun simctl shutdown "<udid>"` |

## Android emulator

```bash
emulator -list-avds
emulator -avd "<name>" -no-snapshot-save &
adb -s "<serial>" wait-for-device
adb -s "<serial>" shell getprop sys.boot_completed
```

`emulator` blocks, so run it in the background. Repeat the last command until it prints `1`. `adb devices` lists the serial of each running emulator, like `emulator-5554`

| Need | Command |
| --- | --- |
| Install | `./gradlew installDebug`, or `adb -s "<serial>" install -r "<apk>"` |
| Launch | `adb -s "<serial>" shell monkey -p <package> 1` |
| Dark or light mode | `adb -s "<serial>" shell cmd uimode night yes` |
| Screenshot | `adb -s "<serial>" exec-out screencap -p > "<file>.png"` |
| Recording | `adb -s "<serial>" shell screenrecord /sdcard/demo.mp4`, stopped by killing it (3 minutes max), then `adb pull /sdcard/demo.mp4 "<file>.mp4"` |
| App logs | `adb -s "<serial>" logcat -d --pid=$(adb -s "<serial>" shell pidof <package>)` |
| Crashes | `adb -s "<serial>" logcat -b crash -d` |
| Shut down | `adb -s "<serial>" emu kill` |

## Cross platform

| Stack | Run on iOS | Run on Android |
| --- | --- | --- |
| React Native | `npx react-native run-ios --udid "<udid>"` | `npx react-native run-android --deviceId "<serial>"` |
| Expo | `npx expo run:ios --device "<udid>"` | `npx expo run:android --device "<serial>"` |
| Flutter | `flutter run -d "<udid>"` | `flutter run -d "<serial>"` |

Prefer the scripts in the project's `package.json` or docs when it has them. For parallel agents, start Metro on its own port with `--port <port>`
