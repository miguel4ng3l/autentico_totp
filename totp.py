import base64, secrets, time, hashlib, hmac

def gen_seed(bytes):
    """Generate a random seed of the specified number of bytes."""
    if bytes < 16:
        raise ValueError("Seed must be at least 16 bytes long.")

    raw_seed = secrets.token_bytes(bytes)
    encoded_seed = base64.b32encode(raw_seed).decode("ascii")

    return raw_seed, encoded_seed

def totp_generation(seed, w: int = 0): #w es intérvalo: -1 para el anterior, 0 para el actual y 1 para el siguiente
    counter = (int(time.time())+30*w)//30
    msg = counter.to_bytes(8, "big")
    mac = hmac.digest(seed,msg,"sha256")

    offset = mac[-1] & 0x0F
    four_bytes = mac[offset : offset+4]
    raw_int = int.from_bytes(four_bytes, "big")
    code_int = raw_int & 0x7FFFFFFF
    otp_num = code_int % 10**6

    return str(otp_num).zfill(6)

def totp_is_valid(seed: bytes, totp: str):
    current_totp = totp_generation(seed)
    previous_totp = totp_generation(seed, -1)
    next_totp = totp_generation(seed, 1)

    if current_totp == totp:
        return True
    elif previous_totp == totp:
        return True
    elif next_totp == totp:
        return True
    else:
        print("El código no es válido.")
        return False


if __name__=="__main__":
    #seed = gen_seed(32)
    seed = b'\x99\xd6\xc3\xa1\xa5\x0e\xd9\x9b1G\xdbbR\x8ft\x0c\xde\x87\xd1\xb3vb\x8fPZ\x06\xd6Z\xfbA8\xa4'
    print(totp_generation(seed, 1))
    print(totp_generation(seed))
    print(totp_generation(seed, -1))
    print(totp_is_valid(seed, "767195"))