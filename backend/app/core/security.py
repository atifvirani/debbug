from passlib.context import CryptContext

# Setup bcrypt context
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    Verifies a plain string against a bcrypt hash.
    """
    return pwd_context.verify(plain_password, hashed_password)

def verify_tablet_pin(input_pin: str, config_pin: str) -> bool:
    """
    Verifies the numeric PIN for tablet access.
    """
    return input_pin == config_pin

def get_password_hash(password: str) -> str:
    """
    Helper to hash passwords (useful for creating new admins later).
    """
    return pwd_context.hash(password)