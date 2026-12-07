# Evidence scope and limitations

- Six V-API findings use original severity labels: three High and three Medium. No fresh reproduction or independent CVSS calculation was performed.
- Five additional API exercises use 2019 numbering, whereas the study uses the 2023 category structure. Keep these frameworks distinct.
- HTTP 422 alone does not establish injection. Input acceptance does not establish backend execution.
- Five GraphQL lab reports describe completion; selected original completion screenshots corroborate only their respective labs.
- Petstore observations are from a public demo API; intended access policy and authorization scope are not established by the source. Ratings are historical and unverified.
- Gateway material is conceptual, not a deployed or tested gateway.
- No raw tokens, credentials, flags, payloads, victim identifiers, raw requests or original unreviewed screenshots are published.
- Remediation is proposed, not retested.
- Source repositories are supplied ZIP snapshots; no live repository or external service was queried.
