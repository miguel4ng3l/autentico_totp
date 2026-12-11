import hashlib, os, base64, secrets, totp, database, hmac
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.exceptions import InvalidTag
from pathlib import Path

master_key_file = Path("master.key")
local_salt_file = Path("salt.key")

def create_master_key():
    master_key = AESGCM.generate_key(256).hex()
    master_key_file.touch()
    master_key_file.write_text(master_key, encoding="utf-8")
    return master_key

def create_local_salt():
    local_salt = os.urandom(16).hex()
    local_salt_file.touch()
    local_salt_file.write_text(local_salt, encoding="utf-8")
    return local_salt

def id_hashing(id): # el id debe ser el username
    anonim_id = hashlib.pbkdf2_hmac("sha256", id.encode("utf-8"), local_salt, 100_00)
    return anonim_id.hex()

def pswd_hashing(pswd): # funciones no tan seguras por el momento
    random_salt = secrets.token_bytes(16)
    pswd_hash = hashlib.pbkdf2_hmac("sha256", pswd.encode("utf-8"), random_salt, 100_000)
    return pswd_hash.hex(), random_salt.hex()

def pswd_hash_compare(pswd, id):
    conn, cursor = database.connect_db()
    original_pswd_hash, random_salt = database.search_in_id(cursor, id, ("pswd_hash","random_salt"))

    input_pswd_hash = hashlib.pbkdf2_hmac("sha256", pswd.encode("utf-8"), random_salt, 100_00)
    return hmac.compare_digest(original_pswd_hash, input_pswd_hash)

def encrypt_seed(seed, id):
    id_bytes = bytes.fromhex(id)
    nonce = secrets.token_bytes(12)
    aesgcm = AESGCM(master_key)
    encrypted_seed = aesgcm.encrypt(nonce, seed, id_bytes)
    return nonce.hex(), encrypted_seed.hex()

def decrypt_seed(seed, id):
    conn, cursor = database.connect_db()
    nonce = database.search_in_id(cursor, id, "nonce") #esto no debería hacerlo aquí sino en main.py
    aesgcm = AESGCM(master_key)
    decrypted_seed = aesgcm.decrypt(nonce, seed, id)
    return decrypted_seed

if master_key_file.exists(): # Almacenar master_key en el sistema
    master_key_hex = master_key_file.read_text(encoding="utf-8").strip()
    master_key = bytes.fromhex(master_key_hex)
else:
    master_key = bytes.fromhex(create_master_key())

if local_salt_file.exists():
    local_salt = bytes.fromhex(local_salt_file.read_text(encoding="utf-8"))
else:
    local_salt = bytes.fromhex(create_local_salt())

'''id=id_hashing("1234", local_salt)
semilla = totp.gen_seed(32)

semilla_e = encrypt_seed(semilla[0], id)

print(f"El nonce: {semilla_e[0]}, la semilla encriptada {semilla_e[1]}, la semilla raw {semilla[0]}, y la semilla codificada {semilla[1]}")
'''
if __name__=="__main__":
    contra="1234"
    contra_hash, contra_salt = pswd_hashing(contra)
    print(f'La contraseña es {contra}, su hash en hex {contra_hash}, y en binario es {bytes.fromhex(contra_hash)}, y la sal es {contra_salt}')
    