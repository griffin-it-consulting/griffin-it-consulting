# Can another engineer reproduce this release?

**English** · [Español](devsecops.md) · [All examples](../SOLUTIONS.md) · [DevSecOps Platform](https://github.com/griffin-it-consulting/aws-devsecops-platform)

**Start with two builds from the same source.** The local test packages the project twice and compares both ZIP files. A second test checks what happens when a supplied digest does not match.

| Check | Expected result |
| --- | --- |
| Build twice from the same files in the same environment | Both ZIPs have the same SHA-256 digest. |
| Supply a mismatched digest | Extraction stops before the destination is created. |
| Supply the correct digest | The extracted directory contains the README. |

Before publishing, I’d repeat the build on a separate runner and verify the release signature. These tests cover local reproducibility and file integrity. They leave publisher identity unverified.

## Try it locally

From the root of [DevSecOps Platform](https://github.com/griffin-it-consulting/aws-devsecops-platform), use a Python environment with the packages in [requirements.txt](https://github.com/griffin-it-consulting/aws-devsecops-platform/blob/main/requirements.txt).

```sh
python -m unittest discover -s tests -p test_platform.py -k distribution -v
```

Look for `test_distribution` and `test_distribution_digest_precedes_extraction`. Both use temporary directories.

[Source](https://github.com/griffin-it-consulting/aws-devsecops-platform/blob/main/devsecops/packaging.py) · [Tests](https://github.com/griffin-it-consulting/aws-devsecops-platform/blob/main/tests/test_platform.py) · [GitHub Actions](https://github.com/griffin-it-consulting/aws-devsecops-platform/actions/workflows/ci.yml)

---

[Request a review for your project](https://griffin-it-consulting.github.io/contact.html?service=GitHub%20Actions) · [What to include](../PROJECT-BRIEF.md)
