import totp, base64, qrcode
from pathlib import Path

def generate_qr(username, seed):
    encoded_seed = base64.b32encode(seed)
    issuer="Auténtico%20TOTP"
    uri="otpauth://totp/"+issuer+":"+username+"?secret="+encoded_seed+"&issuer="+issuer+"&algorithm=SHA256&digits=6&period=30"
    qr = qrcode.make(uri)
    #qr.save(Path("qr.png")) # type: ignore
    return qr

def show_qr(username, seed):
    qr = generate_qr(username, seed)
    return False

if __name__=="__main__":
    qr = qrcode.make("googles.com")
    qr.save(Path("qr.png")) # type: ignore
