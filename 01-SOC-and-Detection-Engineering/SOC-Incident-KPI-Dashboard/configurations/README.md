# Security and configuration notes

## Original configuration and portfolio changes

The supplied Python generator contained a plaintext password and a specific OpenSearch hostname. Both are removed from the portfolio copy, along with the default login in that script. Rotate the exposed credential wherever used or reused, review original Git history and any access logs, and remove sensitive content from accessible repository history as appropriate. Deleting a current file does not remove historic copies. Never put credentials into command history or screenshots.

The generator now reads `OPENSEARCH_HOST`, `OPENSEARCH_USER` and `OPENSEARCH_PASSWORD` from the environment. This is a documentation change; authenticated ingestion was not executed or validated. It generates a new randomized dataset and can overwrite the CSV in its working directory and append documents to the destination index. For reproducibility use the supplied snapshot and offline analyzer instead.

## Terraform security review

`infra/main.tf` preserves the original configuration as historical evidence. Its wildcard principal and `es:*` action allow broad requests at the domain-policy layer. Fine-grained access control and TLS do not substitute for restricting network access and permissions. Do not deploy unchanged. Use a private/VPC domain where feasible, restrict authorized access and actions, use dedicated least-privilege roles, and protect Terraform state (sensitive variables may still appear there). No cloud resources were created or modified for this package.

## Dashboard import

The saved objects export includes a data view and four visualizations. Import only into an authorized test environment with compatible OpenSearch Dashboards and the expected index mapping. The original Terraform specifies OpenSearch 2.15 while the export includes dashboard metadata version 3.5.0; compatibility was not tested. A one-year time filter is visible in the original capture; select August 2026 to reproduce the dataset window if necessary.
