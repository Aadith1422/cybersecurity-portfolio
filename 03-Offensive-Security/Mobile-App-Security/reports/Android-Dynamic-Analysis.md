# Android dynamic analysis

The June 4 lab setup documents Genymotion Android 11, ADB, Frida, Objection and Burp Suite readiness. The runtime report records successful demonstrations of root detection bypass in OWASP UnCrackable Level 1 and certificate pinning bypass in HTTP Toolkit Pinning Demo, without modifying the APKs. The public portfolio retains outcomes only.

## InsecureShop — combined assessment
The report documents ten findings, with static evidence for nine and dynamic evidence for nine (not identical subsets). The Cognito identity pool identifier was static-only; runtime credential interception was dynamic-only. Reported findings include insecure storage, exported components, unvalidated deep links, WebView URL loading and TLS validation weaknesses.

The report states that pinning is absent and invalid certificates are accepted; interception was reported without needing a pinning bypass. This is distinct from the HTTP Toolkit demo. An identity pool ID alone is not a secret or proof of unauthorized AWS access, and instrumentation on a rooted lab device does not independently prove a production vulnerability. Backend infrastructure was outside scope.

No exploit scripts, credentials or network payloads are included.
