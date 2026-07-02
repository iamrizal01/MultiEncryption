## 2024-07-02 - Removed Hardcoded Secret and Insecure Fallback in Encryption Logic
**Vulnerability:** A hardcoded key (`rizzxd`) was used in `looping()` and a deterministic hardcoded fallback logic (XOR with `0xAA`) was used in layer 3 encoding/decoding if a key was missing. This created a major security risk for unauthorized decrypting.
**Learning:** Hardcoding cryptographic keys and creating deterministic, non-random fallbacks makes the encryption process trivial to reverse engineering and extremely insecure.
**Prevention:** Keys should be sourced from environment variables or secure vault managers. Fallback operations should securely error or raise exceptions instead of applying predictable operations.
