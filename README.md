<div align="center">

<a href="https://griffin-it-consulting.github.io/"><img src="https://raw.githubusercontent.com/griffin-it-consulting/griffin-it-consulting/main/assets/banner.png" alt="Griffin IT Consulting. Independent AWS consulting. Written reviews from USD 49." width="100%"></a>

[Español](README.es.md) · [Sample report](https://griffin-it-consulting.github.io/assets/reports/review-en.html) · [Services and pricing](https://griffin-it-consulting.github.io/services.html) · [Request a review](https://griffin-it-consulting.github.io/contact.html)

</div>

I’m **Emanuel González Michea**, an independent AWS consultant based in Chile. I help engineering teams decide whether to ship a change, test it first or rethink the design. My written reviews cover the expected cost, access permissions and what to check before rollout.

## Should an API run an extra ECS task all day?

In this example, traffic peaks for four predictable hours a day. Adding a third task during that window costs **USD 6 more per month** in compute. Keeping it running around the clock adds **USD 36**.

I’d test the scheduled task first. It should be ready before the peak, keep p95 latency below 300 ms and leave the error rate at or below baseline.

[Read the one-page report](https://griffin-it-consulting.github.io/assets/reports/review-en.pdf) · [Check the assumptions and rollback plan](https://griffin-it-consulting.github.io/assets/reports/review-en.html)

*The workload, rate and thresholds are illustrative.*

## AWS Architecture Series

I built these seven reference projects to explore AWS decisions with sample data. Each one links to its code or design, setup instructions and validation results.

| Project | Question you can explore |
| --- | --- |
| [Secure Cloud Foundation](https://github.com/griffin-it-consulting/aws-secure-cloud-foundation) | Which network routes, IAM roles and audit logs does a new AWS account need? |
| [DevSecOps Platform](https://github.com/griffin-it-consulting/aws-devsecops-platform) | Can two builds produce the same release ZIP? |
| [Container Platform](https://github.com/griffin-it-consulting/aws-container-platform) | How much CPU and memory will an ECS service reserve as it scales? |
| [Serverless SaaS](https://github.com/griffin-it-consulting/aws-serverless-saas-platform) | How should a worker handle a duplicate job or a tenant mismatch? |
| [Cloud Security & CSPM](https://github.com/griffin-it-consulting/aws-cloud-security-platform) | Which missing facts could change the priority of a security finding? |
| [Intelligent FinOps](https://github.com/griffin-it-consulting/aws-intelligent-finops) | How long would a Terraform change take to pay for itself? |
| [AI Business Automation](https://github.com/griffin-it-consulting/aws-ai-business-automation) | Can a sales team check consent and approve a reply before simulated delivery? |

[Compare demos, tests and limitations](SOLUTIONS.md) · [Explore architecture diagrams](https://griffin-it-consulting.github.io/#case-4)

## Credentials

<img src="https://raw.githubusercontent.com/griffin-it-consulting/griffin-it-consulting/main/assets/certifications/aws-developer-associate.png" alt="" height="26" align="center"> [AWS Certified Developer – Associate](https://www.credly.com/badges/c7b45e88-75bf-41cf-9637-da95e00c4543) · <img src="https://raw.githubusercontent.com/griffin-it-consulting/griffin-it-consulting/main/assets/certifications/comptia-security-plus.png" alt="" height="26" align="center"> [CompTIA Security+ ce](https://www.credly.com/badges/896d0fff-96f8-4eb8-8428-bc3d9430b7ce)

Higher Technical Degree in Cloud Administration, Instituto Profesional Providencia, Chile. Graduated with distinction.

## Discuss an AWS change

[Request a review](https://griffin-it-consulting.github.io/contact.html) or email [emanuelgm1998@gmail.com](mailto:emanuelgm1998@gmail.com) with the proposed change, the decision you need to make and your target date.

[Project brief](PROJECT-BRIEF.md) · [LinkedIn](https://www.linkedin.com/in/griffin-it-consulting/) · [Griffin IT Consulting](https://griffin-it-consulting.github.io/)
