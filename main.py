import totp
import signin
import database

username = signin.sign_username()
password = signin.sign_password()
name = signin.sign_name()

seed = totp.gen_seed(20)
print("La semilla codificada es:", seed["encoded_seed"])