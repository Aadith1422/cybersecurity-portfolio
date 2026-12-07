# InsecureBankv2 findings

Source: `InsecureBankv2_Security_Report.md`, 6. Summary of Findings. Ratings are reproduced from the findings table, not independently rescored. See [validation](../evidence/validation.md).

| ID | Finding | Source severity | Source score |
|---|---|---|---|
| STATIC-001 | Exported activities — authentication bypass | Critical | 9.8 |
| STATIC-002 | Hardcoded AES encryption key | Critical | 9.1 |
| STATIC-003 | Credentials stored in SharedPreferences | Critical | 8.8 |
| STATIC-004 | All network traffic over plaintext HTTP | Critical | 9.1 |
| STATIC-005 | WebView file:// injection from external storage | Critical | 8.8 |
| STATIC-006 | android:debuggable="true" in production | High | 7.7 |
| STATIC-007 | android:allowBackup="true" — ADB extraction | High | 6.8 |
| STATIC-008 | Exported BroadcastReceiver without permission | High | 7.5 |
| STATIC-009 | Exported ContentProvider without permission | High | 7.5 |
| STATIC-010 | Hardcoded backdoor username | High | 7.3 |
| STATIC-011 | WebViewClient — no URL validation / SSL handling | Medium | 5.9 |
| STATIC-012 | Excessive and unjustified permissions | Info | N/A |
