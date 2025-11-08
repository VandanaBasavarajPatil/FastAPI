from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash_password(password: str):
    # bcrypt supports passwords up to 72 bytes
    if not password:
        raise ValueError("Password cannot be empty.")
    password = password[:72]
    return pwd_context.hash(password)

def verify_password(plain_password, hashed_password):
    if not plain_password:
        return False
    plain_password = plain_password[:72]
    return pwd_context.verify(plain_password, hashed_password)
