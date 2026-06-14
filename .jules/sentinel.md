## 2024-05-18 - [CRITICAL] Remove hardcoded secret and fix execution context
**Vulnerability:** A hardcoded secret "rizzxd" was used as an encryption key, and the infinite loop was executed even when the script was imported as a module.
**Learning:** Hardcoded secrets compromise security by allowing anyone with codebase access to decrypt data. Also, not using `if __name__ == "__main__":` at the file level properly causes unintended execution loops during imports.
**Prevention:** Use environment variables (like `ENCRYPTION_KEY`) for sensitive keys. Always wrap script execution entry points in an `if __name__ == "__main__":` block at the module level.
