import totp, signin, database, qr

uname = None
seed  = None

def start():
    conn, cursor = database.connect_db()
    global uname, seed
    while True:
        print("1. Registrar usuario\n2. Iniciar sesión\n3. Salir")

        match input("> ").strip():
            case "1":
                uname, seed = signin.new_signin(conn,cursor) #  no hace commit hasta que se termina el programa
                otp_menu()
            case "2":
                uname, seed = signin.login(cursor)
                otp_menu()
            case "3":
                database.close_db()
                break 

def otp_menu():
    global uname, seed
    while True:
        print("1. Mostrar códigos\n2. Mostrar QR\n3. Validar código\n4. Cerrar sesión")
        match input("> ").strip():
            case "1":
                totp.show_otp_codes(seed)
            case "2":
                qr.show_qr(uname, seed)
            case "3":
                print("Ingrese el código:")
                totp.code_is_valid(seed, input())
            case "4":
                uname = None
                seed = None
                break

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