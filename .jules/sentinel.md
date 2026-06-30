## 2024-03-24 - Critical: Hardcoded Secret and Insecure Fallback in Encryption Logic
**Vulnerability:** A hardcoded secret (`"rizzxd"`) was present in the execution script alongside an insecure fallback (`0xAA`) in the encryption/decryption layers used when a key is omitted.
**Learning:** Development defaults often become embedded as production functionality, creating significant risks if they fail insecurely. An attacker leveraging the fallback could trivialise the encryption, and a hardcoded key in the code guarantees total compromise.
**Prevention:** Always require secrets to be passed via secure environment contexts. Ensure crypto functionality strictly validates required parameters and fails securely (e.g., throwing a `ValueError`) rather than adopting an insecure fallback posture.
