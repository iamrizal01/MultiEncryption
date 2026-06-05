## 2024-06-11 - Hardcoded Encryption Key Removal
**Vulnerability:** The custom XOR cipher was using a hardcoded encryption key (`rizzxd`) within the `encryption.py` script. This meant the key was directly exposed in the source code, making it trivial for an attacker to decrypt the data.
**Learning:** Hardcoding secrets directly in the source code violates fundamental security practices because version control systems and codebases shouldn't store sensitive information. Secrets need to be externalized.
**Prevention:** We now retrieve the `ENCRYPTION_KEY` securely from the environment using `os.environ.get("ENCRYPTION_KEY")` and added a secure failure mechanism that stops execution if the secret is missing. Never embed keys directly in the script or in the repository.
