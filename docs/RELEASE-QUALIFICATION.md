# SPDW Purge Cleaner — Release Qualification

## Product boundary

SPDW Purge Cleaner is a Debian-family desktop utility for inspection and controlled cleanup. Scanning is read-only. Deletion is a separate, explicit operation with protected-path, mountpoint, dry-run and audit-log gates. It is not a general disk-repair tool and must never cross filesystem or mount boundaries.

## Automated acceptance

- Core unit tests cover scanning, category sizing, duplicate detection and kernel retention.
- Dry-run performs no deletion.
- Protected system/home paths and mountpoints are rejected at both UI planning and primitive deletion boundaries.
- Recursive deletion fails closed when nested mount inspection is denied or a mount boundary is detected.
- Symlink deletion removes only the link and never follows its target.
- Deletion failures remain observable and report zero verified bytes freed.
- Package tests and Debian metadata checks pass.

## Desktop acceptance

Record distro/release, architecture, desktop session, package version and SHA-256. Test install/upgrade/uninstall, normal-user execution, pkexec boundary, scan cancellation, dry-run, protected paths, mountpoint refusal, audit log permissions and recovery after partial deletion. Use disposable fixtures or a dedicated test filesystem; never test destructive behavior on user data.

## Release blockers

- Any path outside the selected root or across a mount boundary can be deleted.
- A dry-run changes filesystem state.
- A recursive deletion failure is reported as successful bytes freed.
- Audit data or state files have unsafe ownership/permissions.
- Missing install/upgrade validation on supported Debian-family releases.

## Target

Target artifact: Debian-family .deb. Existing version remains unchanged; do not bump or publish until the distro matrix, package lifecycle and destructive-operation safety review are complete.
