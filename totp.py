import base64, secrets, time, hashlib, hmac

def gen_seed(bytes):
    """Generate a random seed of the specified number of bytes."""
    if bytes < 16:
        raise ValueError("Seed must be at least 16 bytes long.")

    raw_seed = secrets.token_bytes(bytes)
    encoded_seed = base64.b32encode(raw_seed).decode("ascii")

    return raw_seed, encoded_seed

def totp_generation(seed, w: int = 0): #w is interval, could be either 1, 0 or -1
    counter = (int(time.time())+w*30)//30
    msg = counter.to_bytes(8, "big")
    mac = hmac.digest(seed,msg,"sha256")

    offset = mac[-1] & 0x0F
    four_bytes = mac[offset : offset+4]
    raw_int = int.from_bytes(four_bytes, "big")
    code_int = raw_int & 0x7FFFFFFF
    otp_num = code_int % 10**6

    return str(otp_num).zfill(6)


if __name__=="__main__":
    seed = gen_seed(32)
    print(totp_generation(seed[0]))
    print(totp_generation(seed[0]))