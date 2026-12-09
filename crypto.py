import hashlib, os, base64, secrets, totp
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.exceptions import InvalidTag
from pathlib import Path

master_key_file = Path("master.key")
local_salt_file = Path("salt.key")

def create_master_key():
    master_key = AESGCM.generate_key(256)
    master_key_file.touch()
    master_key_file.write_text(master_key.hex(), encoding="utf-8")
    return master_key

def create_local_salt():
    local_salt = os.urandom(16)
    local_salt_file.touch()
    local_salt_file.write_text(local_salt.hex(), encoding="utf-8")
    return local_salt

def id_anonimizer(id): # el id debe ser el username
    salt = os.urandom(16)
    anonim_id = hashlib.pbkdf2_hmac("sha256", id.encode("utf-8"), salt, 100_000)
    return anonim_id, anonim_id.hex(), salt

def encrypt_seed(seed, id):
    nonce = secrets.token_bytes(12)
    aesgcm = AESGCM(master_key)
    encrypted_seed = aesgcm.encrypt(nonce, seed, id)
    return nonce, encrypted_seed

if master_key_file.exists():
    master_key_hex = master_key_file.read_text(encoding="utf-8").strip()
    master_key = bytes.fromhex(master_key_hex)
else:
    master_key = create_master_key()

if local_salt_file.exists():
    local_salt = local_salt_file.read_text(encoding="utf-8")
else:
    local_salt = create_local_salt()

id=id_anonimizer("1234")[0]
semilla = totp.gen_seed(32)

semilla_e = encrypt_seed(semilla[0], id)

print(f"El nonce: {semilla_e[0]}, la semilla encriptada {semilla_e[1]}, la semilla raw {semilla[0]}, y la semilla codificada {semilla[1]}")

# Almacenar master_key en el sistema