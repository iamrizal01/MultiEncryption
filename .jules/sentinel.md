## 2024-06-15 - Removed Hardcoded Encryption Key
**Vulnerability:** The script previously hardcoded an encryption key (`custom_key = "rizzxd"`) inside the script's `looping` function. This is a critical security vulnerability as it exposes the symmetric encryption key used for layer 3 to anyone viewing the source code, nullifying the security of the XOR cipher.
**Learning:** Hardcoding secrets directly in the source code is a common anti-pattern that violates the principle of keeping secrets out of version control and easily accessible code locations.
**Prevention:** Always read secrets, API keys, and encryption keys from a secure source such as environment variables (e.g. using `os.environ.get("ENCRYPTION_KEY")`) or a dedicated secret management service.
