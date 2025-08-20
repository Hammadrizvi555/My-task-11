from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.core.exceptions import ValidationError
from . import services

@csrf_exempt
def register_controller(request):
    if request.method == "POST":
        data = request.POST
        try:
            response = services.register_user(
                full_name=data.get("full_name"),
                email=data.get("email"),
                password=data.get("password"),
                confirm_password=data.get("confirm_password"),
            )
            return JsonResponse(response)
        except ValidationError as e:
            return JsonResponse({"ok": False, "message": str(e)}, status=400)
    return JsonResponse({"ok": False, "message": "Invalid method"}, status=405)

@csrf_exempt
def login_controller(request):
    if request.method == "POST":
        data = request.POST
        response = services.login_user(
            request,
            email=data.get("email"),
            password=data.get("password"),
        )
        return JsonResponse(response)
    return JsonResponse({"ok": False, "message": "Invalid method"}, status=405)

@csrf_exempt
def logout_controller(request):
    if request.method == "POST":
        response = services.logout_user(request)
        return JsonResponse(response)
    return JsonResponse({"ok": False, "message": "Invalid method"}, status=405)

def me_controller(request):
    user_id = request.session.get("user_id")
    if user_id:
        return JsonResponse({"ok": True, "user_id": user_id})
    return JsonResponse({"ok": False, "message": "Not logged in"}, status=401)
