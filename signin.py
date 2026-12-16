import database, crypto, totp, base64

def sign_username(cursor):
    print("Escriba el nombre de usuario:")
    while True:
        username = input().lower()
        anonimized_user = crypto.id_hashing(username)

        try:
            if database.search_by_id(cursor, anonimized_user, "uname_hash"):
                raise ValueError("El nombre de usuario ya existe.")
            if username == "":
                raise ValueError("El nombre de usuario no puede estar vacío.")
            return username, anonimized_user
        except ValueError as error:
            print(f"{error} Por favor escoja otro.")

def sign_password():
    print("Escriba la contraseña (mínimo 8 caracteres con símbolos, letras (mayúsculas y minúsculas) y números):")
    while True:
        password = input()

        try:
            if len(password) < 8:
                raise ValueError("La contraseña no puede ser menor de 8 caracteres.")
            if not verify_password(password):
                raise ValueError("La contraseña debe tener símbolos, letras (mayúsculas y minúsculas) y números.")
            return password
        except ValueError as error:
            print(f"{error} Por favor vuelva a intentar.")

def sign_name():
    print("Escriba su nombre:")
    while True:
        name = input()

        try:
            if name == "":
                raise ValueError("El nombre no puede estar vacío.")
            return name
        except ValueError as error:
            print(f"{error} Intente de nuevo.")

def verify_password(p):
    '''Passwords must have symbols and alphanumeric characters, upper and lower case'''
    if any(not c.isalnum() and not c.isspace() for c in p) and any(c.isalpha() and c.isupper() for c in p) and any(c.isalpha() and c.islower() for c in p) and any(c.isdigit() for c in p):
        return True

def log_username(cursor):
    print("Ingrese su nombre de usuario:")
    while True:
        username=input().lower()
        anonimized_username = crypto.id_hashing(username)
        try:
            if not database.search_by_id(cursor, anonimized_username, "uname_hash"):
                raise ValueError("Ese usuario no existe.")
            return username, anonimized_username
        except ValueError as error:
            print(f"{error} Intente de nuevo")

def log_password(anonimized_username, cursor):
    print("Ingrese su contraseña:")
    while True:
        password = input()
        try:
            if not crypto.passwords_are_equal(password,anonimized_username,cursor):
                raise ValueError("Contraseña inválida.")
            print("Login exitoso.")
            break
        except ValueError as error:
            print(f"{error} Intente de nuevo.")

def new_signin(conn, cursor):
    username, anonimized_username = sign_username(cursor)
    password = sign_password()
    name = sign_name()
    seed = totp.gen_seed(20)

    pswd_hash, random_salt = crypto.pswd_hashing(password)
    encrypted_seed, nonce = crypto.encrypt_seed(seed[0], anonimized_username)

    database.store_data(cursor, anonimized_username, pswd_hash, random_salt, name, encrypted_seed, nonce)
    conn.commit()
    print(f"Usuario registrado\nseed: {seed}")
    return username, seed[0]

def login(cursor): #esto debería estar en signin.py
    username, anonimized_username = log_username(cursor)
    log_password(anonimized_username, cursor)
    seed = crypto.decrypt_seed(anonimized_username, cursor)
    print(f"La semilla en base32 es: {base64.b32encode(seed).decode('ascii')}")
    return username, seed

if __name__ == "__main__":
    #username=sign_username()
    password=sign_password()
    name=sign_name()

    #print(f"{username}, {password}, {name}")
    print("Hola")