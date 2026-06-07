## 2024-06-25 - Hardcoded Custom Key
**Vulnerability:** A hardcoded key `"rizzxd"` was used for the XOR encryption layer in `encryption.py`.
**Learning:** Hardcoded keys are a critical security issue because they can be easily discovered by anyone reading the source code, thus breaking the security guarantee of the custom XOR encryption step entirely.
**Prevention:** Keys and other secrets must always be loaded via environment variables (e.g. `os.environ.get('ENCRYPTION_KEY')`) or secure configuration managers instead of hardcoded in source. Also fail securely if the secret is not found.
