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

def get_otps(seed):
    return totp_generation(seed, -1), totp_generation(seed), totp_generation(seed, 1)

def show_otp_codes(seed):
    while True:
        previous_otp, actual_otp, next_otp = get_otps(seed)

        print(f"El código actual es {actual_otp}\nEl anterior y siguiente: {previous_otp} {next_otp}")
        now = int(time.time())
        next_counter = (now//30)+1
        remaining_secs_then = next_counter*30-now

        for i in range(remaining_secs_then):
            print(f"\rTiempo restante: {remaining_secs_then-i:02d} segundos", end="")
            time.sleep(1)

        print("\n1. Volver a ver códigos TOTP\n2. Regresar al menú anterior")
        if input("> ").strip() !=  "1":
            break

def code_is_valid(seed, code):
    previous_otp, actual_otp, next_otp = get_otps(seed)
    if code != actual_otp and code != previous_otp and code != next_otp:
        print("El código no es válido.")
        return False
    else:
        print("El código es válido.")
        return True

if __name__=="__main__":
    seed = gen_seed(32)
    print(totp_generation(seed[0])[1])
    print(totp_generation(seed[0])[0])