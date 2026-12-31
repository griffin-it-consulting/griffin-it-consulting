# Would a second ECS task fix a slow API?

**English** · [Español](contenedores.md) · [All examples](../SOLUTIONS.md) · [Container Platform](https://github.com/griffin-it-consulting/aws-container-platform)

**I’d run a load test before doubling capacity.** The example configuration tells us what ECS reserves. To find out whether requests finish faster, we need to measure response times under the same load.

| Configuration | Tasks | CPU units | Memory |
| --- | ---: | ---: | ---: |
| Sample API | 1 | 256 | 512 MiB |
| Hypothetical second copy | 2 | 512 | 1,024 MiB |

Keep the image, data and request rate fixed. Compare p95 latency and error rates with one task and then two. If latency barely changes, investigate the bottleneck before committing to the extra compute.

[See a separate decision about scheduling a third task during peak hours](https://griffin-it-consulting.github.io/assets/reports/review-en.html)

## Try it locally

From the root of [Container Platform](https://github.com/griffin-it-consulting/aws-container-platform), use a Python environment with the packages in [requirements.txt](https://github.com/griffin-it-consulting/aws-container-platform/blob/main/requirements.txt).

```sh
python -m container_platform capacity --config config/platform.example.yaml
```

The first row comes from `totals.desired`. The second is a calculation. The command reads a local file and runs no load test.

[Source](https://github.com/griffin-it-consulting/aws-container-platform/blob/main/container_platform/capacity.py) · [Tests](https://github.com/griffin-it-consulting/aws-container-platform/blob/main/tests/test_capacity.py) · [GitHub Actions](https://github.com/griffin-it-consulting/aws-container-platform/actions/workflows/ci.yml)

---

[Request a review for your project](https://griffin-it-consulting.github.io/contact.html?service=ECS%20Fargate) · [What to include](../PROJECT-BRIEF.md)
