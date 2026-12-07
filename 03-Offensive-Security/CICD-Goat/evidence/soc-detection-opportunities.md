# Proposed SOC monitoring

These are analyst recommendations, not implemented or validated detections. Baseline approved administrative activity and correlate identities, times, jobs and source changes before escalating.

## White Rabbit
Alert on pipeline-definition changes, credential-binding changes and unexpected secret-like output; correlate with PR identity.

## Duchess
Review secret-scanning alerts and correlate publishing activity with approved release jobs.

## Cheshire Cat
Alert on controller-local build execution and unexpected changes to node configuration.

## Twiddledum
Monitor dependency and lockfile changes, package provenance failures and unusual build output.

## Dodo
Correlate S3 access policy changes, public access findings and successful builds with policy violations.

## Hearts
Alert on new or modified agents, verification-policy changes and unexpected controller SSH destinations.

Sources to collect: Git audit events, Jenkins build and administrative logs, secret scanner alerts (redacted), package integrity results, cloud configuration audit records and controller network connection metadata. Restrict log access and never intentionally log credentials.
