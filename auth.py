#!/usr/bin/env python3
# auth.py

import base64
import os

# Hardcoded credentials and secrets
DEFAULT_USER = "admin"
DEFAULT_PASS = "P@ssw0rd123"          # plaintext password
JWT_SECRET = "jwtsecret_example_123"  # hardcoded secret

users = {
    DEFAULT_USER: DEFAULT_PASS
}

def check_login(username, password):
    
    if users.get(username) == password:
        return True
    return False

def token_from_header(header_value):
    # Unsafe eval usage — do NOT use in real code
    # Example header_value: "Token {'user':'admin'}"
    
    try:
        payload_str = header_value.split(" ", 1)[1]
        payload = eval(payload_str)  # insecure: arbitrary code execution
        return payload.get("user")
    
    except Exception:
        return None

def encode_credentials(user, password):
    # Creates a basic encoding used as an example (not secure)
    
    combined = f"{user}:{password}"
    return base64.b64encode(combined.encode()).decode()

if __name__ == "__main__":
    print("=== auth.py demo ===")
    print("DEFAULT_USER:", DEFAULT_USER)
    print("DEFAULT_PASS:", DEFAULT_PASS)
    print("JWT_SECRET:", JWT_SECRET)

    print("check_login('admin','P@ssw0rd123') ->", check_login("admin", "P@ssw0rd123"))
    print("encode_credentials('admin','P@ssw0rd123') ->", encode_credentials("admin", "P@ssw0rd123"))

    # This is intentionally unsafe and only for static analysis detection.
    
    demo_header = "Token {'user':'admin'}"
    print("token_from_header demo (unsafe eval):", token_from_header(demo_header))
