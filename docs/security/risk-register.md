# Security Risk Register

## SEC-RISK-001 — Pillow vulnerability

| Attribute | Value |
|---|---|
| Status | Open - mitigated |
| Risk acceptance | Pending owner approval |
| Dependency | Pillow 13.0.0 |
| CVE | CVE-2026-137940 |
| Advisory | GHSA-rr9w-vmjp-9cg9 |
| Upstream severity | Medium |
| Project exposure | Estimated low |
| Patched release | Not reported |
| Detection tool | pip-audit 2.10.1 |
| Risk owner | Repository maintainer |

### Description

Pillow ImageMath integer division and modulo operations
can trigger a hardware exception.

The installed version is affected according to the
GitHub Security Advisory.

### Project applicability

Pillow is used exclusively for local graphical asset
generation and optimization.

Reviewed scripts:

- scripts/generate_ginny.py
- scripts/optimize_ginny.py
- scripts/prepare_branding.py

No direct usage of ImageMath, unsafe_eval or lambda_eval
was identified during the source inspection.

The repository publishes static graphical assets and
does not expose an image-processing service.

### Mitigation

- Process only trusted local image assets.
- Avoid ImageMath operations.
- Keep Pillow pinned to an explicit version.
- Do not expose image-processing scripts as public services.
- Do not suppress the vulnerability in security audits.

### Remediation

Upgrade to a verified patched stable release when available.

Repeat dependency auditing and graphical asset regression
testing after upgrading.

### Closure criteria

- A patched stable release is available.
- requirements.txt references the corrected version.
- pip-audit no longer reports this vulnerability.
- Graphical asset regression tests pass.

### References

- https://github.com/advisories/GHSA-rr9w-vmjp-9cg9
- https://github.com/python-pillow/Pillow/pull/10641
- https://nvd.nist.gov/vuln/detail/CVE-2026-137940
