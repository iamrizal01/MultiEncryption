## 2023-10-24 - Hardcoded Secret & Insecure Fallback in Encryption Tool
**Vulnerability:** The `encryption.py` script contained a hardcoded secret (`"rizzxd"`) and an insecure fallback for missing keys in its custom encoding/decoding layers.
**Learning:** This implementation risks exposing the secret via source control. Fallbacks like default operations over missing secrets give a false sense of security.
**Prevention:** Always require secrets to be passed via secure channels (e.g. environment variables) and fail securely (e.g., exit or raise exceptions) when they are missing.
