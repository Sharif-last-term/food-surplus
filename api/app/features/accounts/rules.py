from hashlib import scrypt

from pydantic import SecretStr


def password_hash(password: SecretStr, salt: bytes) -> bytes:
    return scrypt(password.get_secret_value().encode(), salt=salt, n=2**15, r=8, p=3, maxmem=64 * 1024 * 1024)
