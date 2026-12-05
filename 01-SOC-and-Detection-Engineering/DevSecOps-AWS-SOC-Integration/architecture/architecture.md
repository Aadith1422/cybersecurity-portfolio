# Architecture

Source: original report pp. 6–8, 33–39.

![Original report architecture diagram](local-aws-architecture.png)

```mermaid
flowchart TB
  subgraph Local[Local Ubuntu environment]
    G[GitHub source] --> J[Jenkins 22-stage pipeline]
    J --> S[Security scanners and gates]
    S --> I[Docker image build or selection]
    I --> P[Terraform plan validation]
    P --> ST[Staging container]
    ST --> Z[OWASP ZAP and DAST gate]
    Z --> A[Manual approval and backup]
    A --> V[Pre-apply verification]
    V --> D[Secure Terraform apply and runtime verification]
    J --> JE[Jenkins security events]
    ST --> FE[Flask events]
    D --> FE
    ST --> DE[Docker runtime events]
    D --> DE
    FIM[Endpoint and file integrity events] --> WA[Wazuh agent]
    JE --> WA
    FE --> WA
    DE --> WA
  end
  subgraph AWS[AWS single-node SOC]
    WM[Wazuh manager] --> FB[Filebeat]
    FB --> WI[Wazuh indexer]
    WI --> WD[Wazuh dashboard]
    WD --> SOC[Human-led SOC investigation]
  end
  WA --> WM
```

## Network boundaries
The local Ubuntu laptop hosts Jenkins and the Flask staging and Terraform-managed containers; AWS hosts only the Wazuh SOC. The dedicated AWS VPC contains an EC2 instance with encrypted EBS and required IMDSv2. SSH and agent ingress are restricted to a trusted /32 address; the dashboard is accessed through SSH tunneling. AWS egress remains unrestricted. The local application ports bind to loopback. No actual trusted public IP or cloud identifiers are reproduced here.
