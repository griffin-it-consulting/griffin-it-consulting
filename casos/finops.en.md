# Can this change pay for itself in six months?

**English** · [Español](finops.md) · [All examples](../SOLUTIONS.md) · [Intelligent FinOps](https://github.com/griffin-it-consulting/aws-intelligent-finops)

**Only if the new operating costs stay at or below USD 50 a month.** In this example, compute drops from USD 1,000 to USD 700 a month. The team spends USD 1,000 on implementation and USD 500 on acquisition upfront.

| Extra cost per month | Net savings per month | Payback | Year 1 net benefit |
| ---: | ---: | ---: | ---: |
| USD 50 | USD 250 | 6 months | USD 1,500 |
| USD 100 | USD 200 | 7.5 months | USD 900 |

The six-month target requires USD 1,500 ÷ 6 = USD 250 in monthly savings. That leaves USD 50 of the USD 300 gross reduction for ongoing costs. Before approving the change, I’d ask who will operate it and how much that work will cost. All figures are illustrative.

## Try it locally

From the root of [Intelligent FinOps](https://github.com/griffin-it-consulting/aws-intelligent-finops), use a Python environment with the packages in [requirements.lock](https://github.com/griffin-it-consulting/aws-intelligent-finops/blob/main/requirements.lock).

```sh
python -m finops_platform roi --baseline 1000 --optimized 700 --recurring 50 --implementation 1000 --acquisition 500
python -m finops_platform roi --baseline 1000 --optimized 700 --recurring 100 --implementation 1000 --acquisition 500
```

Compare `payback_months` in the two results. It changes from `6.00` to `7.50` when only `--recurring` changes.

[Source](https://github.com/griffin-it-consulting/aws-intelligent-finops/blob/main/finops_platform/finance.py) · [Tests](https://github.com/griffin-it-consulting/aws-intelligent-finops/blob/main/tests/test_financial.py) · [GitHub Actions](https://github.com/griffin-it-consulting/aws-intelligent-finops/actions/workflows/local-validation.yml)

---

[Request a review for your project](https://griffin-it-consulting.github.io/contact.html?service=Cloud%20costs) · [What to include](../PROJECT-BRIEF.md)
