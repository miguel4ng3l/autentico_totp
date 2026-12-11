import database, crypto

def sign_username(cursor):
    print("Escriba el nombre de usuario:")
    while True:
        username = input()
        anonimized_user = crypto.id_hashing(username)

        try:
            if database.search_by_id(cursor, anonimized_user, "uname_hash"):
                raise ValueError("El nombre de usuario ya existe.")
            if username == "":
                raise ValueError("El nombre de usuario no puede estar vacío.")
            return anonimized_user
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

def log_username():
    print("Ingrese su nombre de usuario:")
    return input()

def log_password():
    print("Ingrese su contraseña:")
    return input()

if __name__ == "__main__":
    #username=sign_username()
    password=sign_password()
    name=sign_name()

    #print(f"{username}, {password}, {name}")
    print("Hola")