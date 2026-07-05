## 2026-07-05 - Fix Hardcoded Key
**Vulnerability:** Hardcoded encryption key and an insecure 0xAA fallback.
**Learning:** Insecure defaults and hardcoded secrets make the custom XOR layer useless against attackers.
**Prevention:** Use environment variables for secrets and fail securely if missing.
