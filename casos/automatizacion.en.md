# What if consent changes after approval?

[Español](automatizacion.md) · [Compare projects](../SOLUTIONS.md) · [Profile](../README.md)

*Illustrative example using synthetic data. All results are independent of client work.*

A sales representative prepares a reply from a template. A second person approves it, but the contact withdraws consent before delivery.

| Event | Expected outcome |
| --- | --- |
| The requester tries to approve their own reply | Approval is blocked. |
| The contact withdraws consent after approval | The simulated delivery is blocked. |
| A previously delivered event arrives again after a restart | The local history still contains a single delivery. |

Before connecting a real channel, identify which system holds the latest consent record and how the team will handle a failed check. These tests use a temporary SQLite database and send no messages.

## Reproduce the example

Follow the [AI Business Automation quick start](https://github.com/griffin-it-consulting/aws-ai-business-automation#quick-start) and run this command from the project root.

```sh
python -m unittest discover -s tests -p test_sales.py -v
```

[View tests](https://github.com/griffin-it-consulting/aws-ai-business-automation/blob/main/tests/test_sales.py) · [Discuss a similar case](../PROJECT-BRIEF.md)
