import base64
import os
import sys

def custom_encode_layer3(data: bytes, key: str = None) -> bytes:
    if not isinstance(data, bytes):
        data = data.encode()
    
    if key:
        result = bytearray()
        key_bytes = key.encode() if isinstance(key, str) else key
        for i, byte in enumerate(data):
            result.append(byte ^ key_bytes[i % len(key_bytes)])
        return bytes(result)
    else:
        # Sentinel Security Fix: Fail securely instead of using hardcoded fallback
        raise ValueError("Encryption key must be provided")

def custom_decode_layer3(data: bytes, key: str = None) -> bytes:
    if not isinstance(data, bytes):
        data = data.encode()
    
    if key:
        result = bytearray()
        key_bytes = key.encode() if isinstance(key, str) else key
        for i, byte in enumerate(data):
            result.append(byte ^ key_bytes[i % len(key_bytes)])
        return bytes(result)
    else:
        # Sentinel Security Fix: Fail securely instead of using hardcoded fallback
        raise ValueError("Encryption key must be provided")

def encode(data: str, custom_key: str = None):
    data_bytes = data.encode() if isinstance(data, str) else data
    
    enc_l1 = base64.b64encode(data_bytes)
    enc_l2 = base64.b32encode(enc_l1)
    enc_l3 = custom_encode_layer3(enc_l2, custom_key)
    enc_final = base64.b64encode(enc_l3)
    
    print(f"\nOriginal: {data}")
    print(f"\nENCODING:")
    print(f"Layer 1 (Base64): {enc_l1.decode()}")
    print(f"Layer 2 (Base32): {enc_l2.decode()}")
    print(f"Layer 3 (Custom):  {enc_final.decode()}")
    
    return enc_final.decode()

def decode(data: str, custom_key: str = None):
    data_bytes = base64.b64decode(data)
    
    dec_l3 = custom_decode_layer3(data_bytes, custom_key)
    dec_l2 = base64.b32decode(dec_l3)
    dec_l1 = base64.b64decode(dec_l2)
    
    print(f"\nEncrypted: {data}")
    print(f"\nDECODING:")
    print(f"Layer 3 decoded: {dec_l3.decode()}")
    print(f"Layer 2 decoded: {dec_l2.decode()}")
    print(f"Layer 1 decoded: {dec_l1.decode()}")
    
    return dec_l1.decode()

def looping():
    custom_key = os.environ.get("ENCRYPTION_KEY")
    if not custom_key:
        print("Error: ENCRYPTION_KEY environment variable is not set.", file=sys.stderr)
        sys.exit(1)

    while True:
        try:
            text = input("Input Text Uhhhhhhh :")
            print("="*50)
            print("ENCODING")
            print("="*50)
            encrypted = encode(text, custom_key)
            print("\n" + "="*50)
            print("DECODING")
            print("="*50)
            decrypted = decode(encrypted, custom_key)
            print(f"\nFinal Result: {decrypted}")
        except EOFError:
            print("\nExiting...")
            break
        except KeyboardInterrupt:
            print("\nExiting...")
            break

if __name__ == "__main__":
    looping()
