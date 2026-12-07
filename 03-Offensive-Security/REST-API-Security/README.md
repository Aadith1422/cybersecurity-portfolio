# REST API, GraphQL & API Gateway Security

**Aadith C H | Cybersecurity portfolio**

Hands-on API security assessments in documented training environments, plus an API gateway design study.

## Scope and results

- Two reported local Docker deployments: V-API and crAPI.
- Six V-API VAPT finding entries (3 High, 3 Medium; source ratings).
- Five additional API exercises, partly overlapping V-API findings.
- Five PortSwigger GraphQL lab reports.
- Five historical Swagger Petstore demo observations, not confirmed vulnerabilities.
- Six conceptual gateway study documents; no deployed gateway evidenced.

## Technology
Burp Suite, Postman, Wfuzz, Docker Compose, Swagger UI, browser developer tools, OWASP API Security Top 10 and GraphQL.

## Documentation

- [Public technical PDF](reports/REST-API-Security-Public-Report.pdf)
- [Technical report](reports/Technical-Report.md)
- [Architecture](architecture/architecture.md)
- [Lab configuration](configurations/README.md)
- [V-API findings](findings/vapi-findings.md)
- [Additional API exercises](reports/API-Lab-Exercises.md)
- [GraphQL findings](findings/graphql-findings.md)
- [Petstore observations](findings/petstore-observations.md)
- [Findings register](findings/findings-register.csv)
- [API gateway design](reports/API-Gateway-Security.md)
- [Remediation and retest plan](evidence/remediation-retest.md)
- [SOC monitoring](evidence/soc-monitoring.md)
- [Validation limitations](evidence/validation.md)
- [Source index](evidence/source-index.md)
- [Screenshot index](screenshots/EVIDENCE.md)

## Selected evidence

![V-API interface](screenshots/vapi-interface.png)

![Private GraphQL posts completion](screenshots/graphql-private-posts-solved.png)

![Private GraphQL fields completion](screenshots/graphql-private-fields-solved.png)

## Ethics and limitations

Only test systems within explicitly authorized scope. Source reports are summarized, not independently replayed. No credentials, exploit scripts, or raw HTTP captures are included. Recommendations are not completed remediation.
