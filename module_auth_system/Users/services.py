from django.contrib.auth.hashers import make_password, check_password
from django.core.exceptions import ValidationError, ObjectDoesNotExist
from .models import User
from . import validators

def register_user(full_name, email, password, confirm_password):
    email = validators.validate_email(email)
    validators.validate_password(password, confirm_password)

    if User.objects.filter(email=email).exists():
        return {"ok": False, "message": "Email already registered"}

    user = User.objects.create(
        full_name=full_name.strip(),
        email=email,
        password=make_password(password)  # secure hash
    )
    return {"ok": True, "message": f"User {user.email} registered successfully"}

def login_user(request, email, password):
    email = validators.validate_email(email)
    try:
        user = User.objects.get(email=email)
    except ObjectDoesNotExist:
        return {"ok": False, "message": "User not found"}

    if not check_password(password, user.password):
        return {"ok": False, "message": "Invalid credentials"}

    # store user id in session
    request.session["user_id"] = user.id
    return {"ok": True, "message": "Login successful"}

def logout_user(request):
    if "user_id" in request.session:
        request.session.flush()  # clear all session data
        return {"ok": True, "message": "Logout successful"}
    return {"ok": False, "message": "No active session"}
