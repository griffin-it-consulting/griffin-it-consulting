# Seven AWS decisions you can test locally

**English** · [Español](SOLUTIONS.es.md) · [Profile](README.md) · [Project brief](PROJECT-BRIEF.md)

Choose the question closest to yours. Each example includes my recommendation, the reasoning behind it and a command to check the result. The examples use synthetic data and run without AWS credentials.

## Cost and capacity

**[Can this change pay for itself in six months?](casos/finops.en.md)**

In this example, USD 300 in monthly savings minus USD 50 in operating costs leaves USD 250 a month. That covers the USD 1,500 investment in six months. Try doubling the operating costs. [Intelligent FinOps](https://github.com/griffin-it-consulting/aws-intelligent-finops)

**[Would a second ECS task fix a slow API?](casos/contenedores.en.md)**

The API reserves 256 CPU units and 512 MiB. See which numbers double with two tasks and which ones require a load test. [Container Platform](https://github.com/griffin-it-consulting/aws-container-platform)

## Security and infrastructure

**[Why does a HIGH finding score 90 out of 100?](casos/seguridad.en.md)**

A single verified input narrows the range from 30–90 to 30–65. The local model makes the remaining uncertainty visible. [Cloud Security & CSPM](https://github.com/griffin-it-consulting/aws-cloud-security-platform)

**[Should a routine Terraform change replace a VPC?](casos/infraestructura.en.md)**

A local plan check stops a replacement before deployment. The example tests the review policy without touching an AWS account. [Secure Cloud Foundation](https://github.com/griffin-it-consulting/aws-secure-cloud-foundation)

## Releases and application behavior

**[Can another engineer reproduce this release?](casos/devsecops.en.md)**

Compare two release packages and see when extraction stops. The next steps are to verify the signature and repeat the build on another runner. [DevSecOps Platform](https://github.com/griffin-it-consulting/aws-devsecops-platform)

**[What if a contact withdraws consent after approval?](casos/automatizacion.en.md)**

If a contact withdraws consent, a second check blocks the approved reply. The workflow uses SQLite and simulated delivery. [AI Business Automation](https://github.com/griffin-it-consulting/aws-ai-business-automation)

**[What happens when the same job arrives twice?](casos/saas.en.md)**

The in-memory exercise distinguishes a retry from a job that belongs to another tenant. The project covers design and contracts only. [Serverless SaaS](https://github.com/griffin-it-consulting/aws-serverless-saas-platform)

## Planning a pilot

Agree on one measurable outcome, who can approve it and what would trigger a rollback. If you combine projects, decide who owns the network, IAM roles and Terraform state. Check the license for each repository before reuse.

[Describe your change](PROJECT-BRIEF.md) · [Compare services and pricing](https://griffin-it-consulting.github.io/?lang=en#services)
