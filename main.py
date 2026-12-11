import totp, signin, database, crypto, hmac, hashlib

def new_signin(cursor):
    username = signin.sign_username()
    password = signin.sign_password()
    name = signin.sign_name()
    seed = totp.gen_seed(20)

    anonimized_username = crypto.id_hashing(username)
    pswd_hash, random_salt = crypto.pswd_hashing(password)
    encrypted_seed, nonce = crypto.encrypt_seed(seed[0], anonimized_username)

    database.store_data(cursor, anonimized_username, pswd_hash, random_salt, name, encrypted_seed, nonce)
    print(f"uname: {anonimized_username}, pswd_hash: {pswd_hash}, random_salt: {random_salt}, name: {name}, encrypted_seed: {encrypted_seed}, nonce: {nonce}")

conn, cursor = database.connect_db()
#new_signin(cursor)
#conn.commit()
database.show_rows(cursor)
conn.close()


#def login()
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