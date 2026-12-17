# Interview Preparation — `owasp-security-audit-bench`

- **Category:** Cybersecurity and Software QA
- **Target Role:** Cybersecurity Engineer
- **Problem Solved:** Validates outbound URLs for HTTPS enforcement and blocks loopback, private-range, and cloud-metadata IP addresses against SSRF.
- **Testing Strategy:** Deterministic offline tests (`1/1` passing via `PYTHONPATH=src python3 -m unittest discover -s tests -v`).
- **Security & Privacy:** No hardcoded credentials; operates on synthetic or isolated test fixtures.
