---
name: android-agent-platform
description: Operate Android emulators with `android-use` / `agentctl`. Trigger when the user asks to use or control an Android emulator, run or debug Android flows, boot or reset an AVD, restore/save snapshots, launch an automation APK, inspect app state, drive Android UI with Appium, collect artifacts, or troubleshoot `adb`, `android-use`, `agentctl`, provisioning, clock skew, stale automation tokens, or snapshot-state failures.
---

# Android Agent Platform

Last updated: 2026-12-12

## Defaults

- Prefer `android-use` for agent workflows.
- Use raw `agentctl` only for android-agent-platform development or protocol-level debugging.
- Use plain `android-use ...`; the shim activates the platform runtime and config applies SDK paths.
- Before repo-specific flows, check:
```bash
<repo>/.android-use.json
<repo>/.android-use.toml
<repo>/scripts/android-use/
```
- Also check Make/package scripts named for Android verification.
- Do not hardcode machine paths into commands when repo config or scripts exist.

## Choose the workflow

- For repeated interactive commands, start the daemon and use a normal session.
- For repeated YAML runs during development, use the warm pool below. It manages its own sessions. Skip standalone `ready` for this workflow.
- For verification, run the repository gate unchanged. Keep its isolated `--ephemeral` pool and cleanup.
- Check `android-use --json pool status` before launching devices. Account for other live emulators, CPU and memory. Use `--max-emulators 1` for serial development runs when resources are tight. Release your development pool before starting an isolated gate.

## Interactive sessions

For repeated commands, use the same app directory and exported environment throughout. Check daemon status first. Start it if absent.

```bash
export ANDROID_USE_DAEMON=1
android-use --json daemon status
android-use --json daemon start
```

The daemon accelerates repeated state, wait, assertion, API, log and UI calls. Commands run in the foreground if it is absent or busy. It exits after five idle minutes. Restart your daemon after platform updates. In separate shell invocations, set `ANDROID_USE_DAEMON=1` on each call.

Use an existing session by ID when appropriate. For a new interactive workflow run

```bash
android-use ready
android-use state --json
android-use wait --jsonpath '$.startup_state' --equals Ready --timeout 30s
android-use assert --jsonpath '$.network_errors' --empty
```

Later commands auto-use the current active session. If multiple active sessions exist, pass `--session <id>`.

Prefer `android-use wait` to shell polling. Startup, trip and playback fields support change notifications. The CLI handles targeted reads and legacy server fallback automatically.

## Generic Primitives

```bash
android-use call POST /control/reset
android-use call POST /viewer/override --body '{"state":"present"}'
android-use logcat --package --since 2m --lines 200
android-use events --since 2m
android-use mark "before pickup trigger"
android-use gps set --lat 33.776 --lng -118.244
android-use gps verify --timeout 10s
android-use artifact collect
android-use artifact bundle
```

`call` is app-agnostic. Route names and domain semantics belong to the target repo.

Logcat applies the time and line limits on the device before it filters by package. Increase the line window if the package has few recent messages.

## Step Runner

Use repo-owned YAML for repeatable flows:

```bash
android-use run scripts/android-use/e2e-full-trip-lifecycle.yml
```

Supported step actions:
- `call`
- `wait`
- `assert`
- `capture`
- `restart`
- `gps`
- `screenshot`
- `collect`

## UI

Use state/API validation first. Use UI automation when the behavior is visual or interaction-specific:

```bash
android-use ui tree
android-use ui tap --text-selector "Continue"
android-use ui tap --x 540 --y 960
android-use ui type --resource-id "com.example:id/name" --text "Ada"
android-use ui assert --text-selector "Ready"
```

## Machine Contract

- `--json` works on every `android-use` command.
- JSON envelope includes `ok`, `session_id`, `device_serial`, `app_package`, `state`, `artifacts`, and `error`.
- Exit codes:
  - `0` success
  - `10` app assertion failed
  - `20` app unhealthy
  - `30` device/emulator infra
  - `40` timeout
  - `50` tool/config error
- Failed commands auto-collect state, events, logcat where possible, screenshot/UI tree where possible, manifest, and a bundle.

## Config

`android-use` reads:
- shared/user Context tools config
- nearest `.context-tools.toml`
- nearest `.android-use.toml` or `.android-use.json`

Repo-local config can define:
- default AVD
- package/component/main activity
- automation APK variants
- automation port/path
- platform home/artifact dir
- SDK paths
- known snapshots

## Warm development pool

From `nemtadplayer`, repeat the following command against the provisioned snapshot. Substitute `scripts/android-use/e2e-process-restart-recovery.yml` for restart recovery.

```bash
android-use --profile context-dev --json pool run --reuse --snapshot provisioned scripts/android-use/e2e-full-trip-lifecycle.yml
```

Check `data.slots[].warm_reused`. The first run can start a read-only emulator. Later runs verify readiness and reset the scenario before reuse. A failed warm check triggers snapshot restore. Keep the same AVD, profile, snapshot and app settings. Use `--session <id>` from the slot for inspection. Collect diagnostics before another run resets the scenario.

Only stop a pool you own. If a shared pool is in use, choose a separate `ANDROID_AGENT_PLATFORM_HOME` for your workflow and keep it set through cleanup.

## Execution profiles and player gates

Use `android-use --json execution` for effective settings and `android-use --json accel-check` for acceleration diagnostics. The global `--profile context-dev` selects app provisioning. `ANDROID_USE_EXECUTION_PROFILE` selects the host settings.

- `local` is the Mac default.
- `ci` runs headless on hardware-accelerated hosts such as Linux with KVM.
- `codex-cloud` opts into one software emulator. Snapshot restore failed on the tested Codex VM. Use that VM for compilation and unit tests and a hardware-accelerated host for the full device gate.

From `nemtadplayer`, use `make e2e` for the isolated device suite, `make strict-gate` for full verification, or `make reset-local-scenario` to clear the current scenario. See `docs/ops/automation_emulator_platform.md` for provisioning and snapshot setup.

## Failure Triage

- Start with `android-use state --json`, `android-use events --since 2m`, and `android-use logcat --package --since 2m --lines 200`.
- If auth/state looks stale after snapshot restore, relaunch through `android-use ready` or `android-use app stop && android-use app launch`.
- If Appium commands fail, run `android-use doctor`; prefer API/state primitives unless UI evidence is needed.
- Before mutating more state after a failure, run `android-use artifact collect`.

## Finish

Release only resources you started. For an interactive session, use `android-use session end --session <id>`. For a development pool, use `android-use --profile context-dev pool stop` in its original platform home. Leave pre-existing sessions and pools running.

If you started the daemon, stop it from the same directory and environment once commands finish.

```bash
android-use --json daemon stop
unset ANDROID_USE_DAEMON
```
