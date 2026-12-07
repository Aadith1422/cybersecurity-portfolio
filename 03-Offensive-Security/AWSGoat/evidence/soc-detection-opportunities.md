# Proposed SOC monitoring

CloudTrail IAM policy and role changes; STS anomalies; S3/DynamoDB data events where enabled; AWS Config noncompliance; WAF logs; VPC Flow Logs and authentication telemetry.

Correlate principal, resource, time, source and approved change records; investigate unexpected privilege modifications, public access changes and suspicious access patterns. Enable required data-plane logging before relying on those events. These are recommendations, not deployed or tested detection rules.
