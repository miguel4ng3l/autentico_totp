import totp
import signin
import database

def new_signin():
    username = signin.sign_username()
    password = signin.sign_password()
    name = signin.sign_name()

    seed = totp.gen_seed(20)
    print("La semilla codificada es:", seed["encoded_seed"])

    return username, password, name, seed

username, password, name, seed = new_signin()

db = database.connect_db()
conn = db["conn"]
cursor = db["cursor"]
database.store_data(cursor, username, password, name, seed["encoded_seed"], "")
conn.commit()
database.show_rows(cursor)
conn.close()