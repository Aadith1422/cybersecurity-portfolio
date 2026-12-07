# iOS static analysis — DVIA-v2

Ten source findings (3 High, 5 Medium, 2 Low) were identified using IPA extraction, binary strings, Ghidra and property-list review. Key issues: embedded credentials and encryption password, PBKDF2 iteration count of 500, authentication state in NSUserDefaults, deprecated hash algorithms, sensitive local storage, internal endpoint/source path disclosure, ATS exception and debug logging.

This is static-only evidence. The source excludes runtime instrumentation, network interception, backend assessment and third-party framework source review. Actual authentication compromise, data decryption and endpoint access are not demonstrated. No iOS screenshot or IPA was supplied.

The additional iOS security feature, vulnerability indicators and secure implementation documents are educational references, not additional findings or proof of testing.
