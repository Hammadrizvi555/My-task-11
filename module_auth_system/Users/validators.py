import re
from django.core.exceptions import ValidationError

def validate_email(email: str):
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    if not re.match(pattern, email or ""):
        raise ValidationError("Invalid email format")
    return email.lower().strip()

def validate_password(password: str, confirm_password: str):
    if password != confirm_password:
        raise ValidationError("Passwords do not match")
    if len(password) < 6:
        raise ValidationError("Password must be at least 6 characters")
    if not re.search(r'[A-Z]', password):
        raise ValidationError("Password must contain an uppercase letter")
    if not re.search(r'[0-9]', password):
        raise ValidationError("Password must contain a number")
