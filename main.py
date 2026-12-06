import totp

seed = totp.gen_seed(20)
print("La semilla codificada es:", seed["encoded_seed"])