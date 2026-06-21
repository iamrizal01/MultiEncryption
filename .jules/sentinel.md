## 2024-06-21 - Hardcoded secret and insecure fallback
**Vulnerability:** A hardcoded key ('rizzxd') was present in the application flow, and the encryption logic contained an insecure fallback (XORing with 0xAA) when no key was provided.
**Learning:** Default fallbacks for encryption keys weaken security by creating a predictable cipher, and hardcoded keys in scripts are easily discovered.
**Prevention:** Always require a key for encryption operations, read keys securely from the environment, and fail explicitly (e.g., raise an error or exit) if missing.
