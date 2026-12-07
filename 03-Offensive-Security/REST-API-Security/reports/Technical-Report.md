# REST API, GraphQL & API Gateway Security

Prepared for Aadith C H | Public portfolio synthesis

## Scope and methodology
Two local vulnerable API deployments were documented. V-API assessments used Burp Suite, Postman, Docker and browser tools. Five additional exercises and five PortSwigger GraphQL reports are separate source records. The gateway documents cover design concepts only.

## Findings
| ID | Finding | Severity |
| --- | --- | --- |
| API-01 | Broken object level authorization | High |
| API-02 | Sensitive data exposure | High |
| API-03 | Information disclosure | Medium |
| API-04 | Improper error handling | Medium |
| API-05 | Excessive data exposure | High |
| API-06 | Lack of rate limiting | Medium |

## GraphQL
| Lab | Weakness |
| --- | --- |
| Accessing private GraphQL posts | Private content/fields exposed |
| Accidental exposure of private GraphQL fields | Sensitive account fields exposed |
| Bypassing GraphQL brute force protections | Request-level controls insufficient for multiple operations |
| Finding a hidden GraphQL endpoint | Hidden API and unauthorized operations reported |
| Performing CSRF exploits over GraphQL | State-changing requests lacked sufficient CSRF protection |

## Evidence boundaries
Petstore observations are unverified demo behavior; no confirmed production vulnerabilities. Five additional API exercises overlap the V-API assessment and one injection claim rests on insufficient evidence. No gateway deployment or retest is established. See the linked findings and evidence files in the project README.

## Recommendations
Enforce ownership and resolver-level authorization, minimize returned data, validate input, protect cookie-authenticated mutations, limit operations and authentication attempts, and implement sanitized observability. Controls remain proposed.
