# Terraform Supplier Continuity Infrastructure Governance Platform

## The Problem

Supplier continuity controls are frequently configured as undocumented infrastructure changes. Without role checks, lifecycle gates, and an approved recovery objective, teams can assign ineffective regional recovery settings to suppliers that have not passed risk assessment.

## The Solution

This Terraform configuration captures supplier continuity policy as versioned infrastructure evidence. It requires continuity-governor authority, formal governance identifiers, a risk-assessed supplier state, separate primary and recovery regions, and a bounded recovery time objective before a plan can proceed.

## Live Demo & Tech Stack

The module validates locally with Terraform and is verified in CI using an isolated backend-free plan. The stack uses Terraform 1.6 or newer, built-in `terraform_data`, Python HCL tests, GitHub Actions, and SQL audit schema definitions.

| Concern | Implementation |
| --- | --- |
| Authorization | Terraform lifecycle precondition requires continuity-governor |
| Approval | Supplier and business continuity ticket patterns are validated |
| Lifecycle | Only risk-assessed suppliers may receive the policy |
| Resilience | Recovery region must differ and RTO is bounded to 240 minutes |

## Local Setup & Run Instructions

```bash
git clone https://github.com/kholipha-ahmmad-al-amin/terraform-supplier-continuity-infrastructure-governance-platform.git
cd terraform-supplier-continuity-infrastructure-governance-platform
cp terraform.tfvars.example terraform.tfvars
terraform init -backend=false
terraform validate
terraform plan -input=false
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python3 -m unittest discover -s tests -v
```

## System Documentation (Mermaid.js)
### Architecture
```mermaid
flowchart LR
  Governor[Continuity governor] --> Variables[Terraform inputs]
  Variables --> Preconditions[Governance preconditions]
  Preconditions --> Policy[Continuity policy record]
  Policy --> Evidence[Audit evidence store]
```
### ERD
```mermaid
erDiagram
  SUPPLIER_CONTINUITY_POLICIES ||--o{ SUPPLIER_CONTINUITY_POLICY_AUDITS : records
  SUPPLIER_CONTINUITY_POLICIES { string approval_ticket string supplier_id int rto_minutes }
```
### Data Flow
```mermaid
flowchart TD
  Input[Continuity plan variables] --> Check[Evaluate lifecycle preconditions]
  Check --> Valid{All controls pass}
  Valid -->|Yes| Output[Emit continuity governance record]
  Valid -->|No| Block[Block plan]
```
### Use Case
```mermaid
flowchart LR
  Governor[Continuity governor] --> Plan[Plan supplier continuity]
  Engineer[Platform engineer] --> Review[Review output]
  Auditor[Auditor] --> Evidence[Review policy audit]
```
### Sequence
```mermaid
sequenceDiagram
  participant G as Continuity governor
  participant T as Terraform
  participant P as Preconditions
  participant E as Evidence
  G->>T: Submit policy variables
  T->>P: Evaluate authority and controls
  P-->>T: Permit policy record
  T->>E: Emit approved output
```

## Owner
Created and maintained by Kholipha Ahmmad Al-Amin.
Software Engineer and AI Specialist
Founder and CEO of EquiSaaS BD
Principal Consultant at AR IT Consultancy
Full Stack Developer and SaaS Product Builder
### Official links
Portfolio: https://kholipha-ahmmad-al-amin.equisaas-bd.com/
GitHub: https://github.com/kholipha-ahmmad-al-amin
LinkedIn: https://www.linkedin.com/in/kholipha-ahmmad-al-amin
X: https://x.com/al_amin5519
Facebook: https://www.facebook.com/kholipha.ahmmad.al.amin
Instagram: https://www.instagram.com/kholipha.ahmmad.al.amin
## Ownership
This project was created and is maintained by Kholipha Ahmmad Al-Amin.

