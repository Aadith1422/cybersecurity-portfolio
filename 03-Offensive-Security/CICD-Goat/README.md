# CI/CD Goat - Security Assessment

**Aadith C H | Authorized CI/CD security lab | Source report dated 19 November 2026**

## Overview
CI/CD Goat is an intentionally vulnerable training environment. This portfolio documents six challenges from the original 35-page report, with a defensive focus on pipeline trust, credentials, build isolation, dependencies, infrastructure policy and SSH agent security. The report records 1,100 combined challenge points (2 Easy, 3 Moderate, 1 Hard). No production systems were assessed.

## Findings
| Challenge | Difficulty | Points | OWASP CICD-SEC |
|---|---|---:|---|
| [White Rabbit](findings/CICD-01.md) | Easy | 100 | 4, 6 |
| [Duchess](findings/CICD-02.md) | Easy | 100 | 6 |
| [Cheshire Cat](findings/CICD-03.md) | Moderate | 200 | 1 |
| [Twiddledum](findings/CICD-04.md) | Moderate | 200 | 3 |
| [Dodo](findings/CICD-05.md) | Moderate | 200 | 7 |
| [Hearts](findings/CICD-06.md) | Hard | 300 | 1, 6 |

## Technology stack
Jenkins, Gitea, Docker lab services, CTFd, Git, Gitleaks, Python/PyPI, Node.js/npm, Terraform, LocalStack and SSH.

## Documentation
- [Public assessment report (PDF)](reports/CICD-Goat-Public-Report.pdf)
- [Technical report](reports/Technical-Report.md)
- [Logical architecture](architecture/architecture.md)
- [Findings register (CSV)](findings/findings-register.csv)
- [OWASP mapping](evidence/owasp-mapping.md)
- [SOC monitoring opportunities](evidence/soc-detection-opportunities.md)
- [Remediation and retest plan](evidence/remediation-retest.md)
- [Evidence scope](evidence/validation.md)

## Selected completion evidence
![Twiddledum completion](screenshots/twiddledum-completion.png)

![Dodo completion](screenshots/dodo-completion.png)

See the [evidence index](screenshots/EVIDENCE.md).

## Scope and limitations
Results are based on the supplied report, not independent lab replay. Six challenges are documented; Mad Hatter and other challenges are not claimed. Severity is an illustrative qualitative production-impact assessment, not an original CVSS rating. Remediations and monitoring are proposed, not deployed or retested. Flags, tokens, exploit code, credential-capture logs and the original PDF are excluded.
