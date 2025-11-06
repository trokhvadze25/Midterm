import hmac, hashlib, os

key = b"secretkey123"
file_path = r"C:\Users\Temo\Desktop\Mid\Task3\data.txt"  

with open(file_path, "rb") as f:
    msg = f.read()

hmac_hex = hmac.new(key, msg, hashlib.sha256).hexdigest()
print("HMAC (SHA-256):", hmac_hex)
