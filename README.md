<img src="assets/portfolio/banner-en.png" width="100%" alt="Emanuel G. Michea, Cloud Engineer. AWS architecture, security and FinOps">

<div align="center">

[Español](README.es.md) · [Projects](#projects) · [Skills](#skills-and-where-to-check-them) · [Certifications](#certifications) · [LinkedIn](https://www.linkedin.com/in/emanuel-g-michea-b6b202449/) · [Email](mailto:emanuelgm1998@gmail.com)

</div>

I’m a Cloud Engineer in Chile. I build AWS infrastructure with Terraform, Python and GitHub Actions, with a focus on security and cost.

I hold the **AWS Certified Developer – Associate** and **CompTIA Security+** certifications. I deployed five of the projects below in my own AWS account, tested them and deleted them the same day. Each one keeps its screenshots, results and known limits.

## Projects

These are personal projects with fictitious data, not client work.

### Deployed and tested in AWS

| Project | What I verified | Main limit |
| --- | --- | --- |
| **[Containers on ECS Fargate](https://github.com/griffin-it-consulting/aws-container-platform)**<br>Terraform · ALB · ECR | Both tasks were healthy and the service answered correctly | HTTPS, autoscaling and load not tested in AWS |
| **[Container delivery with security gates](https://github.com/griffin-it-consulting/aws-devsecops-platform)**<br>GitHub Actions · WAF · ECS | WAF blocked a simulated malicious request and let the normal one through | Deployed by hand; delivery from GitHub has not run against AWS |
| **[Security alerts pipeline](https://github.com/griffin-it-consulting/aws-cloud-security-platform)**<br>SQS · Lambda · DynamoDB | All 9 test alerts were stored and none failed | No real Security Hub alerts yet |
| **[Audited AWS network](https://github.com/griffin-it-consulting/aws-secure-cloud-foundation)**<br>VPC · CloudTrail · KMS | Audit logs reached an encrypted bucket with public access blocked | The traffic alarm has not been triggered |
| **[Terraform cost review](https://github.com/griffin-it-consulting/aws-intelligent-finops)**<br>Python · Athena · DynamoDB | 6 of 7 components worked, each tested separately | No real bill; it does not prove savings |

### Design and local work

| Project | What works today | Main limit |
| --- | --- | --- |
| **[Multi-tenant serverless design](https://github.com/griffin-it-consulting/aws-serverless-saas-platform)** | A simulator detects repeated jobs and rejects another customer’s job | Never deployed |
| **[Sales approval workflow](https://github.com/griffin-it-consulting/aws-ai-business-automation)**<br>Python · SQLite | The same inquiry sent twice leaves one simulated message | Uses no AI and no AWS |

**Short on time?** Start with [Containers](https://github.com/griffin-it-consulting/aws-container-platform/blob/main/README.md#tested-in-aws) for infrastructure or [Security alerts](https://github.com/griffin-it-consulting/aws-cloud-security-platform/blob/main/README.md#tested-in-aws) for security. The [gallery](https://griffin-it-consulting.github.io/?lang=en#projects) has the screenshots.

## Skills and where to check them

| Area | Tools | See it in |
| --- | --- | --- |
| Infrastructure as code | Terraform, simulated tests, plan review | [Secure Cloud Foundation](https://github.com/griffin-it-consulting/aws-secure-cloud-foundation/tree/main/terraform) |
| Containers | ECS Fargate, ECR, Application Load Balancer | [Container Platform](https://github.com/griffin-it-consulting/aws-container-platform/tree/main/terraform) |
| CI and code security | GitHub Actions, Checkov, Trivy, Gitleaks | [DevSecOps workflows](https://github.com/griffin-it-consulting/aws-devsecops-platform/tree/main/.github/workflows) |
| Cloud security | KMS, CloudTrail · IAM, WAF | [Foundation modules](https://github.com/griffin-it-consulting/aws-secure-cloud-foundation/tree/main/terraform/modules) · [DevSecOps](https://github.com/griffin-it-consulting/aws-devsecops-platform/tree/main/terraform) |
| Events and data | Lambda, SQS, DynamoDB | [Alerts pipeline](https://github.com/griffin-it-consulting/aws-cloud-security-platform/tree/main/terraform) |
| Programming and cost data | Python with automated tests, Athena | [FinOps](https://github.com/griffin-it-consulting/aws-intelligent-finops) |

## How I work

- **I keep the evidence.** Every AWS test has a record of what was tested and what was not.
- **I show the failures.** The alerts pipeline [failed on its first deployment](https://github.com/griffin-it-consulting/aws-cloud-security-platform/blob/main/VALIDATION.md#aws-test--2026-12-26). The causes and fixes are documented.
- **I explain the decisions.** The [seven exercises](SOLUTIONS.md) show the reasoning behind each project, and you can run them without an AWS account.

## Certifications

<p>
<a href="https://www.credly.com/badges/c7b45e88-75bf-41cf-9637-da95e00c4543"><img src="assets/certifications/aws-developer-associate.png" alt="" height="30" align="middle">&nbsp; AWS Certified Developer – Associate</a><br>
<a href="https://www.credly.com/badges/896d0fff-96f8-4eb8-8428-bc3d9430b7ce"><img src="assets/certifications/comptia-security-plus.png" alt="" height="30" align="middle">&nbsp; CompTIA Security+ ce</a><br>
<a href="https://www.credly.com/badges/f972389d-ac86-4ac6-8838-763461348dc6"><img src="assets/certifications/amd-rocm-associate.png" alt="" height="30" align="middle">&nbsp; AMD ROCm Certified Associate</a>
</p>

Each link opens the credential on Credly.

**Education:** Higher Technical Degree in Cloud Administration, Instituto Profesional Providencia (Chile). Graduated with distinction.

## Contact

Hiring for a Cloud or AWS role? Write to me on [LinkedIn](https://www.linkedin.com/in/emanuel-g-michea-b6b202449/) or by [email](mailto:emanuelgm1998@gmail.com).
