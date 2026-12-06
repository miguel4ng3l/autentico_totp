import totp
import signin
import database

seed = totp.gen_seed(20)
print("La semilla codificada es:", seed["encoded_seed"])