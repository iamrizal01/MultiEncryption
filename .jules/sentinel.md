## 2024-06-18 - Hardcoded secret in encryption script
**Vulnerability:** A hardcoded key (`custom_key = "rizzxd"`) was used for the XOR cipher layer in `encryption.py`.
**Learning:** Hardcoding secrets directly in the source code can expose sensitive data and make the system vulnerable to attackers who can read the repository or access the source code.
**Prevention:** Use environment variables (e.g., `os.environ.get("ENCRYPTION_KEY")`) or a secure vault mechanism to load secrets securely at runtime. Fail securely if the environment variable is not set.