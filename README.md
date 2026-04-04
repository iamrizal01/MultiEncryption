<div align="center">

# 🔐 MultiEncryption

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Author](https://img.shields.io/badge/Author-iamrizal01-blue?style=for-the-badge)

A simple, interactive Python script that applies multiple layers of encoding and custom XOR encryption to secure your text data.

</div>

---

## 📖 Overview

**MultiEncryption** is an experimental Python tool designed to encode and decode text using a multi-layered approach. It combines standard encoding schemes with a custom XOR cipher to obfuscate data. This project is great for learning about basic cryptography, string manipulation, and byte encoding in Python.

## ✨ Features

* **Multi-Layered Architecture:** Secures text through 4 distinct encoding stages.
* **Custom XOR Cipher:** Features a custom Layer 3 encryption that uses a key-based XOR operation (defaults to a predefined key or `0xAA`).
* **Interactive CLI:** An infinite loop prompt that makes it easy to test strings on the fly.
* **Detailed Logging:** Prints out the result of each layer during both the encoding and decoding processes so you can see exactly how the data transforms.

## ⚙️ How It Works

The script processes data through the following pipeline:

### 🔒 Encoding Process
1. **Layer 1:** The raw string is encoded into **Base64**.
2. **Layer 2:** The Base64 output is encoded into **Base32**.
3. **Layer 3 (Custom):** The Base32 output is converted to bytes and XOR'd against a custom key (e.g., `rizzxd`).
4. **Final Wrap:** The XOR'd bytes are encoded into **Base64** one last time to ensure the final output is safely printable.

### 🔓 Decoding Process
The decoding process exactly reverses the steps above to retrieve the original plain text.

## 🚀 Usage

### Prerequisites
* Python 3.x installed on your system.

### Installation
Clone the repository to your local machine:
```bash
git clone [https://github.com/iamrizal01/MultiEncryption.git](https://github.com/iamrizal01/MultiEncryption.git)
cd MultiEncryption
```

### 🤝 Contributing
Contributions, issues, and feature requests are welcome! Feel free to check the issues page.
<div align="center">
Developed with ❤️ by <a href="https://www.google.com/sear###ch?q=https://github.com/iamrizal01">RizzXD</a>
</div>
