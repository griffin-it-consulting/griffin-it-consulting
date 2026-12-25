# How much capacity would ECS reserve?

[Español](contenedores.md) · [Compare projects](../SOLUTIONS.md) · [Profile](../README.md)

*Illustrative example using synthetic data. All results are independent of client work.*

The sample API has a fixed task count. Its minimum, desired and maximum capacities are identical.

| Configuration | Tasks | CPU units | Memory |
| --- | ---: | ---: | ---: |
| Sample API | 1 | 256 | 512 MiB |
| Two identical tasks | 2 | 512 | 1,024 MiB |

The second row doubles the reservation by calculation. It says nothing about response time. Replay the same peak load with both configurations and compare p95 latency and errors before increasing capacity.

[See a separate example of scheduled capacity](https://griffin-it-consulting.github.io/assets/reports/review-en.html)

## Reproduce the example

Follow the [Container Platform quick start](https://github.com/griffin-it-consulting/aws-container-platform#quick-start) and run this command from the project root.

```sh
python -m container_platform capacity --config config/platform.example.yaml
```

[View tests](https://github.com/griffin-it-consulting/aws-container-platform/blob/main/tests/test_capacity.py) · [Discuss a similar case](../PROJECT-BRIEF.md)
