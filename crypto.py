import hashlib, os, base64
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.exceptions import InvalidTag
from pathlib import Path

master_key_file = Path("master.key")

def create_master_key():
    master_key = AESGCM.generate_key(256)
    master_key_file.touch()
    master_key_file.write_text(master_key.hex(), encoding="utf-8")
    return master_key

def id_anonimizer(id):
    salt = os.urandom(16)
    anonimized_id = hashlib.pbkdf2_hmac("sha256", id.encode("utf-8"), salt, 100_000).hex()
    return anonimized_id, salt

if master_key_file.exists():
    master_key = master_key_file.read_text(encoding="utf-8")
else:
    master_key = create_master_key()

salt = os.urandom(16)

print(id_anonimizer("1234"))

# Almacenar master_key en el sistema