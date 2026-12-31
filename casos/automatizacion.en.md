# What if a contact withdraws consent after approval?

**English** · [Español](automatizacion.md) · [All examples](../SOLUTIONS.md) · [AI Business Automation](https://github.com/griffin-it-consulting/aws-ai-business-automation)

**Stop the message before delivery.** A sales representative drafts a reply from a template. A second person approves it. The contact then withdraws consent. The example checks consent again at delivery time.

| Scenario | Expected outcome |
| --- | --- |
| The requester tries to approve their own reply | The system rejects the approval. |
| The contact withdraws consent after approval | The system blocks the simulated delivery. |
| A delivered event arrives again after a restart | The history still contains a single delivery. |

Before connecting a real channel, I’d identify the authoritative consent record and agree on what the team should do if that record is unavailable.

## Try it locally

From the root of [AI Business Automation](https://github.com/griffin-it-consulting/aws-ai-business-automation), use Python 3.10 or later.

```sh
python -m unittest discover -s tests -p test_sales.py -v
```

Look for `test_revoked_consent_blocks_existing_approval`. It uses a temporary SQLite database and sends no messages.

[Source](https://github.com/griffin-it-consulting/aws-ai-business-automation/blob/main/automation_platform/engine.py) · [Tests](https://github.com/griffin-it-consulting/aws-ai-business-automation/blob/main/tests/test_sales.py) · [GitHub Actions](https://github.com/griffin-it-consulting/aws-ai-business-automation/actions/workflows/checks.yml)

---

[Request a review for your project](https://griffin-it-consulting.github.io/contact.html?service=Business%20automation) · [What to include](../PROJECT-BRIEF.md)
