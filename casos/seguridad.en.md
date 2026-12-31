# Why does a HIGH finding score 90 out of 100?

**English** · [Español](seguridad.md) · [All examples](../SOLUTIONS.md) · [Cloud Security & CSPM](https://github.com/griffin-it-consulting/aws-cloud-security-platform)

**The local model uses the high end of a range to prioritize review.** With only severity known, the same finding could score anywhere from 30 to 90. I’d verify exposure first because it carries the largest unknown weight in this example.

| Evidence available | Possible score | Priority score |
| --- | ---: | ---: |
| HIGH severity alone | 30–90 | 90 |
| Plus verified exposure of 0 | 30–65 | 65 |

The model assigns 75 points to HIGH and gives severity 40% of the weight, contributing 30 points. Exposure accounts for up to 25 more. Criticality and data sensitivity still account for 35 together. Both inputs are synthetic. The scores are specific to this project and do not represent probabilities.

## Try it locally

From the root of [Cloud Security & CSPM](https://github.com/griffin-it-consulting/aws-cloud-security-platform), use Python 3.10 or later.

```sh
python -c "from security_platform.model import risk; print(risk({'severity':'HIGH'}))"
python -c "from security_platform.model import risk; print(risk({'severity':'HIGH'}, {'exposure':{'value':0,'provenance':'verified'}}))"
```

Compare `minimum`, `maximum` and `score`. The minimum stays at 30. The other two drop by 25 points.

[Source](https://github.com/griffin-it-consulting/aws-cloud-security-platform/blob/main/security_platform/model.py) · [Tests](https://github.com/griffin-it-consulting/aws-cloud-security-platform/blob/main/tests/test_security.py) · [GitHub Actions](https://github.com/griffin-it-consulting/aws-cloud-security-platform/actions/workflows/checks.yml)

---

[Request a review for your project](https://griffin-it-consulting.github.io/contact.html?service=Cloud%20security) · [What to include](../PROJECT-BRIEF.md)
