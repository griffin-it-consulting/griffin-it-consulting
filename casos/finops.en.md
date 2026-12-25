# When would the change pay for itself?

[Español](finops.md) · [Compare projects](../SOLUTIONS.md) · [Profile](../README.md)

*Illustrative example using synthetic data. All results are independent of client work.*

A team expects a change to lower its monthly compute bill from USD 1,000 to USD 700. Operating the new setup costs another USD 50 per month. Implementation costs USD 1,000 and acquisition costs USD 500.

| Measure | Calculation | Result |
| --- | --- | ---: |
| Net monthly savings | 1,000 − 700 − 50 | USD 250 |
| Payback period | 1,500 ÷ 250 | 6 months |
| First-year net benefit | 12 × 250 − 1,500 | USD 1,500 |

If the team requires payback within six months, the proposal just meets that condition. With USD 100 in monthly operating costs, payback rises to **7.5 months**. Verify that estimate before approving the change.

## Reproduce the example

Follow the [Intelligent FinOps quick start](https://github.com/griffin-it-consulting/aws-intelligent-finops#quick-start) and run this command from the project root.

```sh
python -m finops_platform roi --baseline 1000 --optimized 700 --recurring 50 --implementation 1000 --acquisition 500
```

[View tests](https://github.com/griffin-it-consulting/aws-intelligent-finops/blob/main/tests/test_financial.py) · [Discuss a similar case](../PROJECT-BRIEF.md)
