# Should a routine Terraform change replace a VPC?

**English** · [Español](infraestructura.md) · [All examples](../SOLUTIONS.md) · [Secure Cloud Foundation](https://github.com/griffin-it-consulting/aws-secure-cloud-foundation)

**I’d pause the rollout and review why the VPC needs to be replaced.** In this project, even a plan that creates the replacement first also schedules a deletion. The routine deployment check rejects it.

| Sample plan | Local result |
| --- | --- |
| Create a resource for the expected account and profile | Pass |
| Create a replacement and delete the old resource | Stop |
| Use the wrong profile or submit an incomplete plan | Stop |

Before resuming, identify the dependent services, agree on an acceptable interruption window and document a recovery plan. Passing this check only confirms that the plan meets the rules it tests.

## Try it locally

From the root of [Secure Cloud Foundation](https://github.com/griffin-it-consulting/aws-secure-cloud-foundation), use Python 3.10 or later.

```sh
python -B -m unittest discover -s tests/unit -p test_plan_guard.py -v
```

Look for `test_replacement_is_blocked`. The test passes when the checker rejects the sample. It uses local JSON and makes no infrastructure changes.

[Source](https://github.com/griffin-it-consulting/aws-secure-cloud-foundation/blob/main/scripts/check_plan.py) · [Tests](https://github.com/griffin-it-consulting/aws-secure-cloud-foundation/blob/main/tests/unit/test_plan_guard.py) · [GitHub Actions](https://github.com/griffin-it-consulting/aws-secure-cloud-foundation/actions/workflows/terraform-ci.yml)

---

[Request a review for your project](https://griffin-it-consulting.github.io/contact.html?service=AWS%20Terraform) · [What to include](../PROJECT-BRIEF.md)
