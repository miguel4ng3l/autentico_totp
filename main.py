import totp, signin, database, crypto, hmac, hashlib, base64, time

def start():
    conn, cursor = database.connect_db()
    while True:
        print("1. Registrar usuario\n2. Iniciar sesión\n3. Salir")

        match input("> ").strip():
            case "1":
                seed=new_signin(cursor) #  no hace commit hasta que se termina el programa
                otp_menu(seed)
            case "2":
                seed=login(cursor)
                otp_menu(seed)
            case "3":
                database.close_db()
                break 

def otp_menu(seed):
    while True:
        print("1. Mostrar códigos\n2. Validar código\n3. Volver al menú principal")
        match input("> ").strip():
            case "1":
                totp.show_otp_codes(seed)
            case "2":
                print("Ingrese el código:")
                totp.code_is_valid(seed, input())
            case _:
                break

def new_signin(cursor):
    anonimized_username = signin.sign_username(cursor)
    password = signin.sign_password()
    name = signin.sign_name()
    seed = totp.gen_seed(20)

    pswd_hash, random_salt = crypto.pswd_hashing(password)
    encrypted_seed, nonce = crypto.encrypt_seed(seed[0], anonimized_username)

    database.store_data(cursor, anonimized_username, pswd_hash, random_salt, name, encrypted_seed, nonce)
    print(f"Usuario registrado\nseed: {seed}")
    return seed[0]

def login(cursor): #esto debería estar en signin.py
    username = signin.log_username()
    password = signin.log_password()

    anonimized_username = crypto.id_hashing(username)
    if not database.search_by_id(cursor, anonimized_username, "uname_hash"):
        raise ValueError("Ese usuario no existe.")

    if crypto.passwords_are_equal(password,anonimized_username,cursor):
        print("Login exitoso.")
    else:
        raise ValueError("Contraseña inválida")

    seed = crypto.decrypt_seed(anonimized_username, cursor)
    print(f"La semilla en base32 es: {base64.b32encode(seed).decode('ascii')}")
    return seed
    


#conn, cursor = database.connect_db()
#new_signin(cursor)
#conn.commit()
#database.show_rows(cursor)
#login(cursor)
#conn.close()

start()

'''
#username, password, name, seed = new_signin()
username = input()
anonimized_username = crypto.id_hashing(username)
print(anonimized_username)

password = input()
pswd_hash, random_salt = crypto.pswd_hashing(password)
print(pswd_hash, random_salt)

seed = totp.gen_seed(20)[0]
encrypted_seed, nonce = crypto.encrypt_seed(seed, anonimized_username)
print(encrypted_seed, nonce)

db = database.connect_db()
conn = db["conn"]
cursor = db["cursor"]
database.store_data(cursor, anonimized_username, pswd_hash, random_salt, "", encrypted_seed, nonce)
database.show_rows(cursor)

#input_password = input()
#input_pswd_hash = hashlib.pbkdf2_hmac("sha256", input_password.encode("utf-8"), bytes.fromhex(pswd_hash[1]), 100_000).hex()
#print(input_pswd_hash)

#assert pswd_hash[0] == input_pswd_hash, "Los hashes no coinciden"
'''
'''
db = database.connect_db()
conn = db["conn"]
cursor = db["cursor"]
database.store_data(cursor, username, password, name, seed[1], "")
conn.commit()
database.show_rows(cursor)
conn.close()
'''

# Vincular totp_generation y mostrar código con contador, y validarlo.
# Agregar menú de opciones