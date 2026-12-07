# Android static analysis

## DIVA — May 30, 2026
APK decoding, signature inspection, decompilation, manifest/resource review and code search identified eight entries in the static assessment. The separate workflow report documents rebuilding and signing a modified test APK, plus debug-signing observations. Its overlapping items and modification demonstration are not added to the 47-entry count. Rebuild/signature verification is not evidence that SQL injection was fixed.

## InsecureBankv2 — May 29–31, 2026
Twelve entries in the detailed findings table cover exported activities, hardcoded cryptographic material, storage, plaintext HTTP, WebView handling, debug/backup flags, broadcast receiver and provider exposure, an embedded backdoor username and excessive permissions. The source explicitly limits the assessment to static analysis; proof-of-concept text is not proof of execution.

## AndroGoat
Seven entries cover exported receiver/service, debug and backup flags, cleartext configuration, user-installed certificate trust and a deep-link handler. Manifest evidence supports configuration observations; exploitability depends on the runtime context and target platform.

See the per-application findings files and source index.
