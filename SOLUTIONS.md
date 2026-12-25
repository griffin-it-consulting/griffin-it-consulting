# Choose an AWS project

[Español](SOLUTIONS.es.md) · [Profile](README.md) · [Project brief](PROJECT-BRIEF.md)

Start with the decision closest to yours. Each project stands on its own. The links below open the code for a specific test and the latest automated checks.

## Cost and capacity

**[Intelligent FinOps](https://github.com/griffin-it-consulting/aws-intelligent-finops)** · [Test code](https://github.com/griffin-it-consulting/aws-intelligent-finops/blob/main/tests/test_financial.py) · [CI](https://github.com/griffin-it-consulting/aws-intelligent-finops/actions/workflows/local-validation.yml)

The example recovers a USD 1,500 investment in six months. Replace the sample rates and usage with your own figures before budgeting. [Walk through the example](casos/finops.en.md)

**[Container Platform](https://github.com/griffin-it-consulting/aws-container-platform)** · [Test code](https://github.com/griffin-it-consulting/aws-container-platform/blob/main/tests/test_capacity.py) · [CI](https://github.com/griffin-it-consulting/aws-container-platform/actions/workflows/ci.yml)

The sample API reserves 256 CPU units and 512 MiB. A load test must establish whether that capacity meets the latency target. [Walk through the example](casos/contenedores.en.md)

## Security and infrastructure

**[Cloud Security & CSPM](https://github.com/griffin-it-consulting/aws-cloud-security-platform)** · [Test code](https://github.com/griffin-it-consulting/aws-cloud-security-platform/blob/main/tests/test_security.py) · [CI](https://github.com/griffin-it-consulting/aws-cloud-security-platform/actions/workflows/checks.yml)

With severity HIGH and three unknown factors, the local model gives a range of 30–90. Check exposure, criticality and data sensitivity before acting on a real finding.

**[Secure Cloud Foundation](https://github.com/griffin-it-consulting/aws-secure-cloud-foundation)** · [Test code](https://github.com/griffin-it-consulting/aws-secure-cloud-foundation/blob/main/tests/unit/test_plan_guard.py) · [CI](https://github.com/griffin-it-consulting/aws-secure-cloud-foundation/actions/workflows/terraform-ci.yml)

A routine Terraform plan that replaces a resource is blocked. Check ownership of existing services and validate the plan in the target account.

## Software delivery and application design

**[DevSecOps Platform](https://github.com/griffin-it-consulting/aws-devsecops-platform)** · [Test code](https://github.com/griffin-it-consulting/aws-devsecops-platform/blob/main/tests/test_platform.py) · [CI](https://github.com/griffin-it-consulting/aws-devsecops-platform/actions/workflows/ci.yml)

The packaging test builds two ZIPs and compares their digests. Signing and deployment still need a trial in the target environment.

**[Serverless SaaS](https://github.com/griffin-it-consulting/aws-serverless-saas-platform)** · [Test code](https://github.com/griffin-it-consulting/aws-serverless-saas-platform/blob/main/tests/test_replay.py) · [CI](https://github.com/griffin-it-consulting/aws-serverless-saas-platform/actions/workflows/checks.yml)

The replay exercise flags duplicate events and mismatched tenants in memory. The application and deployable Terraform resources remain to be built.

**[AI Business Automation](https://github.com/griffin-it-consulting/aws-ai-business-automation)** · [Test code](https://github.com/griffin-it-consulting/aws-ai-business-automation/blob/main/tests/test_sales.py) · [CI](https://github.com/griffin-it-consulting/aws-ai-business-automation/actions/workflows/checks.yml)

Withdrawing consent blocks a previously approved reply. The local demo uses templates and a simulated delivery channel. [Walk through the example](casos/automatizacion.en.md)

## Planning a pilot

Pick one measurable outcome, name the person who can approve it and decide what would trigger a rollback. If you combine projects, agree on who manages the network, IAM roles and Terraform state. Review each repository’s license before reuse.

[Describe your change](PROJECT-BRIEF.md) · [Compare services](https://griffin-it-consulting.github.io/services.html)
