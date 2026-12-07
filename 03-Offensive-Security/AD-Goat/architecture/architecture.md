# Two distinct lab environments

## AWS lab (source pp. 5–7)
```mermaid
flowchart TD
 A[Administrator workstation] -->|Restricted RDP /32| B
 subgraph V[AWS VPC]
  subgraph P[Public subnet]
   B[BASTION01]
  end
  subgraph Q[Private subnet - no public IP or NAT]
   D[DC01 - AD DS and DNS]
   C[CLIENT01 - Windows Server member]
   C <-->|Domain services| D
  end
  B --> D
  B --> C
 end
```
Design shown; public subnet route-table association requires fresh evidence. Terraform source files were not supplied. Encryption and IMDSv2 are reported but not independently evidenced.

## TryHackMe enumeration (source pp. 1–2, 14–15)
```mermaid
flowchart LR
 A[Authorized low-privilege lab account] --> B[AD object inventory]
 B --> C[SharpHound relationship collection]
 C --> D[BloodHound and Neo4j]
 D --> E[Privilege exposure review]
 E --> F[Defensive recommendations]
```
Separate training domain; not connected to AWS lab. No privilege escalation execution demonstrated.
