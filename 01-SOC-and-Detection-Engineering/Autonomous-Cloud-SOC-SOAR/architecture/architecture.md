# Architecture and data flow

Source: original report sections 3, 5, 6 and 9 (pp. 4–11, 16–17).

## Infrastructure

A dedicated AWS VPC in us-east-1 hosted four EC2 instances: a Docker-based Ubuntu SIEM/SOAR host, a monitored Ubuntu endpoint, a monitored Windows Server 2022 endpoint, and a Kali Linux test host. Two Wazuh v4.9.0 agents were active. The VPC had public/private subnets, three route tables, an internet gateway and a NAT gateway. The report describes five security groups and restricted administrator access. Exact addresses, identifiers and administrator IP are intentionally omitted.

## Logical pipeline

1. Endpoint agents collect Linux authentication, sudo, Apache, FIM and Windows security telemetry.
2. AWS CloudTrail writes control-plane events into an S3 bucket; the Wazuh aws-s3 module polls it at approximately one-minute intervals.
3. Wazuh correlates events and forwards selected rule IDs as JSON to Shuffle.
4. Shuffle normalizes alert data and queries AbuseIPDB, VirusTotal and URLScan.io where observables are valid.
5. Groq LLaMA 3.3 70B classifies alerts as true or false positive and assigns severity using alert and intelligence context.
6. A Python node extracts classification/severity, and the router branches to TheHive tracking or incident alerts.
7. Confirmed critical IAM alerts matching the configured rule family additionally pass through a scoped IAM policy-detachment node.
8. TheHive and Slack receive case and analyst-facing outputs. Benign activity is tracked without analyst paging; FP summaries may still appear in Slack.

The diagram in the project README is a reconstructed logical view, not an original screenshot.
