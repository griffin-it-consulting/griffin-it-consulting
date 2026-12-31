# What happens when the same job arrives twice?

**English** · [Español](saas.md) · [All examples](../SOLUTIONS.md) · [Serverless SaaS](https://github.com/griffin-it-consulting/aws-serverless-saas-platform)

**Check ownership before treating a repeated event as a duplicate.** This SaaS design compares a sample event with a job record. The same event identifier can be valid for two different tenants, so the exercise tracks both identifiers together.

| Event | Local verdict |
| --- | --- |
| First matching delivery for an active tenant | `eligible` |
| Exact retry for that tenant | `duplicate` |
| Job belongs to another tenant | `owner_mismatch` |
| Tenant is inactive | `inactive_tenant` |

The exercise classifies events in memory. It never runs a job. Before relying on this design, I’d test simultaneous retries and recovery after a restart with persistent storage. The application and deployable Terraform resources are still pending.

## Try it locally

From the root of [Serverless SaaS](https://github.com/griffin-it-consulting/aws-serverless-saas-platform), use a Python environment with the packages in [requirements-test.txt](https://github.com/griffin-it-consulting/aws-serverless-saas-platform/blob/main/requirements-test.txt).

```sh
python scripts/replay.py
python -m unittest discover -s tests -p test_replay.py -v
```

The first command prints the four verdicts. The second checks, among other cases, that different tenants can use the same event ID independently.

[Source](https://github.com/griffin-it-consulting/aws-serverless-saas-platform/blob/main/scripts/replay.py) · [Tests](https://github.com/griffin-it-consulting/aws-serverless-saas-platform/blob/main/tests/test_replay.py) · [GitHub Actions](https://github.com/griffin-it-consulting/aws-serverless-saas-platform/actions/workflows/checks.yml)

---

[Request a review for your project](https://griffin-it-consulting.github.io/contact.html?service=Serverless%20SaaS) · [What to include](../PROJECT-BRIEF.md)
