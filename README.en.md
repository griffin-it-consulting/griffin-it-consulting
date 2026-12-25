<div align="center">

<a href="https://griffin-it-consulting.github.io/"><img src="https://raw.githubusercontent.com/griffin-it-consulting/griffin-it-consulting/refs/heads/main/assets/banner.png?v=92401c50" alt="Griffin IT Consulting. Independent AWS consulting. Written reviews from USD 49." width="100%"></a>

[Español](README.es.md) · [Services and pricing](https://griffin-it-consulting.github.io/services.html) · **[Request a review](https://griffin-it-consulting.github.io/contact.html)**

</div>

I’m **Emanuel González Michea**, an independent AWS consultant based in Chile. I review AWS costs, access permissions and infrastructure changes in Terraform and Amazon ECS. I explain in writing what I’d change, why and how to test it before deployment.

## Does this API need a third ECS task all day?

> **Keep production at two tasks.** In staging, replay the same traffic peak with two tasks, then three.

In this example, traffic peaks from noon to 4 pm every day. At a sample rate of USD 0.05 per task-hour, the third task adds **USD 6** in compute for the 120 peak hours in a 30-day month or **USD 36** for all 720 hours.

I’d recommend a pilot only if the third task is ready before the peak, p95 latency stays below 300 ms throughout the peak and the error rate is no higher than with two tasks.

[Read the sample report and rollback plan](https://griffin-it-consulting.github.io/assets/reports/review-en.html) · [One-page PDF](https://griffin-it-consulting.github.io/assets/reports/review-en.pdf)

## AWS Architecture Series

I built these reference projects with sample data. [Try all seven examples locally](SOLUTIONS.md) without AWS credentials.

- [Intelligent FinOps](https://github.com/griffin-it-consulting/aws-intelligent-finops) — See how an extra USD 50 a month extends payback from 6 to 7.5 months.
- [Container Platform](https://github.com/griffin-it-consulting/aws-container-platform) — Compare CPU and memory reservations for one vs. two ECS tasks.
- [Cloud Security & CSPM](https://github.com/griffin-it-consulting/aws-cloud-security-platform) — Find out why a high-severity finding can score anywhere from 30 to 90.
- [Secure Cloud Foundation](https://github.com/griffin-it-consulting/aws-secure-cloud-foundation) — Catch a resource replacement in a routine Terraform plan.
- [DevSecOps Platform](https://github.com/griffin-it-consulting/aws-devsecops-platform) — Check whether two builds produce identical ZIP files.
- [AI Business Automation](https://github.com/griffin-it-consulting/aws-ai-business-automation) — Test whether withdrawing consent blocks an approved reply.
- [Serverless SaaS](https://github.com/griffin-it-consulting/aws-serverless-saas-platform) — Detect duplicate events and jobs assigned to the wrong tenant.

[Explore the architecture diagrams](https://griffin-it-consulting.github.io/#case-4)

## Credentials

<img src="https://raw.githubusercontent.com/griffin-it-consulting/griffin-it-consulting/main/assets/certifications/aws-developer-associate.png" alt="" height="26" align="center"> [AWS Certified Developer – Associate](https://www.credly.com/badges/c7b45e88-75bf-41cf-9637-da95e00c4543) · <img src="https://raw.githubusercontent.com/griffin-it-consulting/griffin-it-consulting/main/assets/certifications/comptia-security-plus.png" alt="" height="26" align="center"> [CompTIA Security+ ce](https://www.credly.com/badges/896d0fff-96f8-4eb8-8428-bc3d9430b7ce)

Higher Technical Degree in Cloud Administration, Instituto Profesional Providencia, Chile. Graduated with distinction.

## Discuss an AWS change

[Request a review](https://griffin-it-consulting.github.io/contact.html) or email [emanuelgm1998@gmail.com](mailto:emanuelgm1998@gmail.com) with the proposed change, the decision you need to make and your target date.

[Project brief](PROJECT-BRIEF.md) · [LinkedIn](https://www.linkedin.com/in/griffin-it-consulting/) · [Griffin IT Consulting](https://griffin-it-consulting.github.io/)
