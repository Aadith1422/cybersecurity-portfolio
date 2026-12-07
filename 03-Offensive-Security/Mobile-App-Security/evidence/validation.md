# Evidence scope and source discrepancies

- InsecureBankv2 executive summary gives 5 Critical, 4 High, 1 Medium, 2 Informational; the detailed table gives 5 Critical, 5 High, 1 Medium, 1 Informational. The register uses the detailed table; CVSS scores are source-reported and not recomputed.
- InsecureShop executive summary gives 2 Critical, 3 High, 3 Medium, 2 Low, while the findings table gives 2 Critical, 3 High, 4 Medium, 1 Low. Its CVSS summary labels several entries differently again. Ratings and numeric scores are preserved from the findings table and are not certified CVSS ratings; several numeric scores do not align with their labels. Reassess before production use.
- DIVA static report has eight findings; workflow report overlaps and contains a separate signing/patching demonstration. No double counting. The reports assign different severities to broad storage permissions.
- AndroGoat source reports seven entries; configuration flags do not prove exploitation. InsecureShop Cognito identity pool identifier alone does not demonstrate credential exposure or cloud compromise; runtime instrumentation alone is not proof of a security flaw.
- iOS findings are static-only. No dynamic or backend test evidence was supplied.
- No APK/IPA, raw proxy logs or full runtime artifacts were supplied. The reports describe testing, but this portfolio does not independently reproduce or verify it.
- Only selected screenshot crops are included. Original source documents contain sensitive strings and exploit details and are not copied. No remediation was independently verified.
