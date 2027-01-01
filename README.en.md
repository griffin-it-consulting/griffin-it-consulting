<a href="https://griffin-it-consulting.github.io/?lang=en"><img src="https://raw.githubusercontent.com/griffin-it-consulting/griffin-it-consulting/main/assets/portfolio/griffin-en.png" width="100%" alt="Emanuel G. Michea · Griffin IT Consulting · AWS architecture, security and FinOps"></a>

<div align="center">

**English** · [Español](README.es.md)

[Services](https://griffin-it-consulting.github.io/?lang=en#services)

</div>

I’m an independent AWS consultant in Chile. I review IAM permissions, internet exposure and costs. I help teams prioritize fixes and verify each change.

## AWS projects

**5 projects tested in AWS** (1 partial) · **2 local simulations** · [42 screenshots](https://griffin-it-consulting.github.io/?lang=en#evidence)

<table>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/griffin-it-consulting/aws-secure-cloud-foundation/blob/main/README.md#architecture"><img src="https://raw.githubusercontent.com/griffin-it-consulting/griffin-it-consulting/main/assets/portfolio/foundation.png" width="100%" alt="Architecture · AWS → CloudTrail → S3"></a>
<p><a href="https://github.com/griffin-it-consulting/aws-secure-cloud-foundation/blob/main/README.md#tested-in-aws"><strong>Secure Cloud Foundation</strong></a></p>
CloudTrail logs reached S3 with KMS encryption and <strong>all four public access blocks</strong> enabled.
</td>
<td width="50%" valign="top">
<a href="https://github.com/griffin-it-consulting/aws-intelligent-finops/blob/main/README.md#architecture"><img src="https://raw.githubusercontent.com/griffin-it-consulting/griffin-it-consulting/main/assets/portfolio/finops.png" width="100%" alt="Architecture · S3 → Athena → USD 146"></a>
<p><a href="https://github.com/griffin-it-consulting/aws-intelligent-finops/blob/main/README.md#tested-in-aws"><strong>Intelligent FinOps</strong></a></p>
Athena and DynamoDB returned <strong>USD 146</strong> on synthetic data. I tested <strong>6 of 7 components</strong> individually in AWS.
</td>
</tr>
<tr>
<td><a href="https://griffin-it-consulting.github.io/?lang=en#evidence-secure-cloud-foundation">Screenshots</a> · <a href="https://github.com/griffin-it-consulting/aws-secure-cloud-foundation/actions/runs/52077180489">CI</a></td>
<td><a href="https://griffin-it-consulting.github.io/?lang=en#evidence-intelligent-finops">Screenshots</a> · <a href="https://github.com/griffin-it-consulting/aws-intelligent-finops/actions/runs/52077176388">CI</a></td>
</tr>
</table>

<details>
<summary><strong>See the other five projects and their evidence</strong></summary>

**Tested in AWS**

- **[DevSecOps Platform](https://github.com/griffin-it-consulting/aws-devsecops-platform/blob/main/README.md#tested-in-aws)** — The application returned 200 for a normal request. AWS WAF blocked a simulated attack with 403. [Screenshots](https://griffin-it-consulting.github.io/?lang=en#evidence-devsecops-platform) · [CI](https://github.com/griffin-it-consulting/aws-devsecops-platform/actions/runs/52077163380)
- **[Container Platform](https://github.com/griffin-it-consulting/aws-container-platform/blob/main/README.md#tested-in-aws)** — Two Fargate tasks passed their health checks. Both `/health` and `/ready` returned 200. [Screenshots](https://griffin-it-consulting.github.io/?lang=en#evidence-container-platform) · [CI](https://github.com/griffin-it-consulting/aws-container-platform/actions/runs/52077167005)
- **[Cloud Security Platform](https://github.com/griffin-it-consulting/aws-cloud-security-platform/blob/main/README.md#tested-in-aws)** — DynamoDB recorded all 9 test findings. None reached the dead-letter queue. [Screenshots](https://griffin-it-consulting.github.io/?lang=en#evidence-cloud-security-platform) · [CI](https://github.com/griffin-it-consulting/aws-cloud-security-platform/actions/runs/52077171863)

**Local simulations and GitHub Actions**

- **[Serverless SaaS](https://github.com/griffin-it-consulting/aws-serverless-saas-platform/blob/main/README.md#tested-locally)** — The simulator detected a duplicate job and rejected a job from a different tenant. [Screenshots](https://griffin-it-consulting.github.io/?lang=en#evidence-serverless-saas-platform) · [CI](https://github.com/griffin-it-consulting/aws-serverless-saas-platform/actions/runs/52077188265)
- **[AI Business Automation](https://github.com/griffin-it-consulting/aws-ai-business-automation/blob/main/README.md#tested-locally)** — Two runs against SQLite produced one contact and one simulated delivery after human approval. [Screenshots](https://griffin-it-consulting.github.io/?lang=en#evidence-ai-business-automation) · [CI](https://github.com/griffin-it-consulting/aws-ai-business-automation/actions/runs/52077184621)

</details>

[Run all seven examples](SOLUTIONS.md) · [Portfolio](https://griffin-it-consulting.github.io/?lang=en#projects)

## Sample AWS review

**Does an API need a third ECS task all day?** In this example, an extra task costs **USD 6 a month** for four peak hours a day versus USD 36 around the clock. Before rollout, I’d verify that p95 latency stays below 300 ms and the error rate doesn’t rise.

[Report](https://griffin-it-consulting.github.io/assets/reports/review-en.html) · [PDF](https://griffin-it-consulting.github.io/assets/reports/review-en.pdf) · [Project brief](PROJECT-BRIEF.md)

## Credentials

<div align="center">
<p>
  <a href="https://www.credly.com/badges/c7b45e88-75bf-41cf-9637-da95e00c4543" title="AWS Certified Developer – Associate"><img src="https://raw.githubusercontent.com/griffin-it-consulting/griffin-it-consulting/main/assets/certifications/aws-developer-associate.png" width="32" align="absmiddle" alt="AWS Certified Developer – Associate"></a>
  &nbsp;
  <a href="https://www.credly.com/badges/896d0fff-96f8-4eb8-8428-bc3d9430b7ce" title="CompTIA Security+ ce"><img src="https://raw.githubusercontent.com/griffin-it-consulting/griffin-it-consulting/main/assets/certifications/comptia-security-plus.png" width="32" align="absmiddle" alt="CompTIA Security+ ce"></a>
  &nbsp;
  <a href="https://www.credly.com/badges/f972389d-ac86-4ac6-8838-763461348dc6" title="AMD ROCm Certified Associate"><img src="https://raw.githubusercontent.com/griffin-it-consulting/griffin-it-consulting/main/assets/certifications/amd-rocm-associate.png" width="32" align="absmiddle" alt="AMD ROCm Certified Associate"></a>
  &nbsp;
  ·
  &nbsp;
  <a href="https://www.credly.com/users/emanuel-gonzalez-michea/badges/credly" title="Credly by Pearson"><img src="https://raw.githubusercontent.com/griffin-it-consulting/griffin-it-consulting/main/assets/portfolio/credly.png" height="16" align="absmiddle" alt="Credly by Pearson"></a>
</p>
</div>

**Higher Technical Degree in Cloud Administration**<br>
Instituto Profesional Providencia · Chile · Graduated with distinction

<a href="https://www.cnachile.cl/"><img src="https://raw.githubusercontent.com/griffin-it-consulting/griffin-it-consulting/main/assets/institution/cna-advanced-badge-hd.png" height="32" alt="CNA Chile · Four-year advanced accreditation for IPP through December 17, 2029" align="middle"></a> &nbsp; <a href="https://ipp.cl/"><img src="https://raw.githubusercontent.com/griffin-it-consulting/griffin-it-consulting/main/assets/institution/ipp-great-place-to-work-2025-2026.png" height="36" alt="Instituto Profesional Providencia · Great Place to Work Chile, Sep 2025 – Sep 2026" align="middle"></a>

---

<p align="center"><strong>Emanuel G. Michea</strong> &nbsp;·&nbsp; Cloud Engineer</p>

<div align="center">

[LinkedIn](https://www.linkedin.com/in/emanuel-g-michea-b6b202449/) &nbsp;·&nbsp; [Email](mailto:emanuelgm1998@gmail.com) &nbsp;·&nbsp; **[Inquiry form](https://griffin-it-consulting.github.io/?lang=en#contacto)**

</div>
