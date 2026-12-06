import base64
import secrets

def gen_seed(bytes):
    """Generate a random seed of the specified number of bytes."""
    if bytes < 16:
        raise ValueError("Seed must be at least 16 bytes long.")

    raw_seed = secrets.token_bytes(bytes)
    encoded_seed = base64.b32encode(raw_seed).decode("ascii")

    return {
        "raw_seed": raw_seed,
        "encoded_seed": encoded_seed
    }

seed = gen_seed(20)
print("La semilla codificada es:", seed["encoded_seed"])