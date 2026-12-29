from cryptography.fernet import Fernet

from app.config import get_settings


#Fernet uses one secret key to encrypt and decrypt Plaid tokens
def _fernet() -> Fernet:
    return Fernet(get_settings().ENCRYPTION_KEY.encode())


def encrypt(plaintext: str) -> str:
    return _fernet().encrypt(plaintext.encode()).decode()


def decrypt(ciphertext: str) -> str:
    return _fernet().decrypt(ciphertext.encode()).decode()
