## 2024-03-24 - Hardcoded Secret in XOR Cipher
**Vulnerability:** The custom XOR cipher key (`rizzxd`) was hardcoded directly in the source code of `encryption.py` inside the `looping` function.
**Learning:** Hardcoded secrets in version control allow anyone with access to the source code to trivially decode any intercepted or stored ciphertext that used this custom encryption layer. It compromises the confidentiality of the encryption entirely.
**Prevention:** Always load secrets, API keys, and encryption keys from secure environment variables or a dedicated secrets management system at runtime. Never commit them to the repository.
